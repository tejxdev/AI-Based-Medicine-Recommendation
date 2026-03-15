from flask import Flask, render_template, request, redirect, url_for, session, flash
from auth_utils import (
    init_db,
    register_user,
    verify_user,
    get_user_id,
    save_history,
    get_history,
    is_admin,
    get_all_users,
    delete_user,
    set_admin_status,
    get_all_history,
)
import os
import pickle
import pandas as pd

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'your_secret_key_here')
init_db()

# load trained model and feature list generated during training
model = pickle.load(open("model.pkl", "rb"))
feature_cols = pickle.load(open("features.pkl", "rb"))
symptom_feature_map = pickle.load(open("symptom_feature_map.pkl", "rb"))

# build master list of symptoms for the UI dropdown
_data = pd.read_csv("dataset/dataset.csv").fillna("")
symptom_cols = [f"Symptom_{i}" for i in range(1, 18)]
all_symptoms = set()
for col in symptom_cols:
    all_symptoms.update([s.strip() for s in _data[col].unique() if isinstance(s, str) and s.strip()])
symptom_list = sorted(all_symptoms)

# load additional information about diseases
desc_df = pd.read_csv("dataset/symptom_Description.csv")
description_map = pd.Series(desc_df.Description.values, index=desc_df.Disease).to_dict()
prec_df = pd.read_csv("dataset/symptom_precaution.csv")
prec_map = prec_df.set_index("Disease").to_dict("index")
med_df = pd.read_csv("dataset/medicine_suggestion.csv")
med_map = med_df.set_index("Disease").to_dict("index")
diet_df = pd.read_csv("dataset/diet_suggestion.csv")
diet_map = diet_df.set_index("Disease").to_dict("index")


# Login required decorator
from functools import wraps

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Admin required decorator
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            return redirect(url_for('login'))
        if not session.get('is_admin'):
            flash('Admin access required.')
            return redirect(url_for('home'))
        return f(*args, **kwargs)
    return decorated_function

@app.route("/")
@login_required
def home():
    return render_template(
        "index.html",
        symptoms=symptom_list,
        username=session.get('username'),
        is_admin=session.get('is_admin'),
    )

@app.route("/predict", methods=["POST"])
@login_required
def predict():
    # collect selected symptom names from the form
    selected = request.form.getlist("symptoms")
    selected = [s.strip() for s in selected if s and s.strip()]
    
    # ensure at least one symptom is selected
    if not selected:
        return render_template(
            "index.html",
            symptoms=symptom_list,
            prediction_text="Please select at least one symptom",
            description="",
            precautions=[],
            medicines=[],
            diet_items=[]
        )
    
    # create feature vector based on presence of symptoms (feature_cols now equal symptom names)
    feature_dict = {col: 0 for col in feature_cols}
    for symptom in selected:
        if symptom in feature_dict:
            feature_dict[symptom] = 1
    # build DataFrame for prediction
    test_df = pd.DataFrame([feature_dict])[feature_cols]
    
    # make prediction
    prediction = model.predict(test_df)[0]
    # Save to user history
    user_id = get_user_id(session['username'])
    save_history(user_id, prediction, ', '.join(selected))
    
    # lookup auxiliary information
    description = description_map.get(prediction, "No description available.")
    prec = prec_map.get(prediction, {})
    precautions = [prec.get(f"Precaution_{i}", "") for i in range(1, 5) if prec.get(f"Precaution_{i}")]
    
    # get medicine and diet suggestions
    med = med_map.get(prediction, {})
    medicines = [med.get(f"Medicine_{i}", "") for i in range(1, 5) if med.get(f"Medicine_{i}")]
    
    diet = diet_map.get(prediction, {})
    diet_items = [diet.get(f"Diet_{i}", "") for i in range(1, 5) if diet.get(f"Diet_{i}")]
    
    return render_template(
        "index.html",
        symptoms=symptom_list,
        prediction_text=f"Predicted Disease: {prediction}",
        description=description,
        precautions=precautions,
        medicines=medicines,
        diet_items=diet_items,
        username=session.get('username'),
        is_admin=session.get('is_admin'),
    )

# Registration
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if register_user(username, password):
            flash('Registration successful. Please log in.')
            return redirect(url_for('login'))
        else:
            flash('Username already exists.')
    return render_template('register.html')

# Login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if verify_user(username, password):
            session['username'] = username
            session['is_admin'] = is_admin(username)
            return redirect(url_for('home'))
        else:
            flash('Invalid username or password.')
    return render_template('login.html')

# Logout
@app.route('/logout')
def logout():
    session.pop('username', None)
    session.pop('is_admin', None)
    flash('Logged out successfully.')
    return redirect(url_for('login'))

# User history
@app.route('/history')
@login_required
def history():
    user_id = get_user_id(session['username'])
    records = get_history(user_id)
    return render_template(
        'history.html',
        records=records,
        username=session.get('username'),
        is_admin=session.get('is_admin'),
    )

# Admin dashboard
@app.route('/admin')
@admin_required
def admin_dashboard():
    users = get_all_users()
    all_history = get_all_history()
    return render_template('admin.html', users=users, history=all_history, username=session.get('username'))

@app.route('/admin/delete_user', methods=['POST'])
@admin_required
def admin_delete_user():
    user_id = request.form.get('user_id')
    if user_id:
        # prevent deleting yourself
        if str(user_id) == str(get_user_id(session['username'])):
            flash('You cannot delete your own admin account.')
        else:
            delete_user(user_id)
            flash('User deleted.')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/toggle_admin', methods=['POST'])
@admin_required
def admin_toggle_admin():
    user_id = request.form.get('user_id')
    if user_id:
        set_admin_status(user_id)
        flash('User admin status updated.')
    return redirect(url_for('admin_dashboard'))


if __name__ == "__main__":
    app.run(debug=True)
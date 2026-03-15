from pathlib import Path

p = Path(r"d:\AI Based Medicine Recommendation\app.py")
text = p.read_text(encoding='utf-8')

if 'Admin dashboard' in text:
    print('Admin routes already present.')
    raise SystemExit(0)

needle = 'if __name__ == "__main__":'
idx = text.find(needle)
if idx == -1:
    raise SystemExit('Could not find main guard in app.py')

admin_block = """# Admin dashboard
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

"""

new_text = text[:idx] + admin_block + text[idx:]
p.write_text(new_text, encoding='utf-8')
print('Inserted admin routes into app.py')

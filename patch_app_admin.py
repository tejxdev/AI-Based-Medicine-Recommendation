from pathlib import Path

p = Path(r"d:\AI Based Medicine Recommendation\app.py")
text = p.read_text(encoding='utf-8')

old1 = 'if __name__ == "__main__":\r\n    app.run(debug=True)\r\n'
old2 = 'if __name__ == "__main__":\n    app.run(debug=True)\n'

new_block = '''# Admin dashboard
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
'''

if old1 in text:
    text = text.replace(old1, new_block)
elif old2 in text:
    text = text.replace(old2, new_block)
else:
    raise SystemExit('Could not find main block to replace')

p.write_text(text, encoding='utf-8')
print('Updated app.py with admin routes')

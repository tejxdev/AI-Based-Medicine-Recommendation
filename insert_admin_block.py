from pathlib import Path

log = []

p = Path(r"d:\AI Based Medicine Recommendation\app.py")
text = p.read_text(encoding='utf-8')

log.append(f"Original length: {len(text)}")

if 'Admin dashboard' in text:
    log.append('Admin dashboard already present; skipping')
    Path(r"d:\AI Based Medicine Recommendation\patch_log.txt").write_text("\n".join(log), encoding='utf-8')
    raise SystemExit(0)

needle = 'if __name__ == "__main__":'
idx = text.find(needle)
log.append(f"Index of main guard: {idx}")
if idx == -1:
    log.append('Could not find main guard')
    Path(r"d:\AI Based Medicine Recommendation\patch_log.txt").write_text("\n".join(log), encoding='utf-8')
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
log.append('Inserted admin routes')
log.append(f"New length: {len(new_text)}")
Path(r"d:\AI Based Medicine Recommendation\patch_log.txt").write_text("\n".join(log), encoding='utf-8')
print('Done')

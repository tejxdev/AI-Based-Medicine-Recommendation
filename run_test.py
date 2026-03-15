from app import app

c = app.test_client()
r = c.get('/')
print('status', r.status_code)
print(r.get_data(as_text=True)[:600])

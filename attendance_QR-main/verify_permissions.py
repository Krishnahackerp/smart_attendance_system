from app import app, init_db, get_db
import unittest

class PermissionTestCase(unittest.TestCase):
    def setUp(self):
        # Configure app for testing
        app.config['TESTING'] = True
        app.config['WTF_CSRF_ENABLED'] = False # Disable CSRF for easier testing
        self.app = app.test_client()
        
        # Initialize DB
        with app.app_context():
            init_db()
            db = get_db()
            # Ensure a teacher exists
            db.execute("INSERT OR IGNORE INTO teachers (name, email, password) VALUES (?, ?, ?)", 
                       ("Test Teacher", "test@teacher.com", "pass"))
            db.commit()

    def login_as_teacher(self):
        return self.app.post('/teacher/login', data=dict(
            email='test@teacher.com',
            password='pass'
        ), follow_redirects=True)

    def login_as_admin(self):
        return self.app.post('/admin/login', data=dict(
            username='admin',
            password='admin123'
        ), follow_redirects=True)

    def test_teacher_permissions(self):
        self.login_as_teacher()
        
        # 1. Test Manage Students Access (Should be OK)
        response = self.app.get('/admin/manage_students')
        self.assertEqual(response.status_code, 200, "Teacher should access Manage Students")
        print("PASS: Teacher can access /admin/manage_students")

        # 2. Test Add Student Access (Should be OK)
        response = self.app.get('/admin/add_student')
        self.assertEqual(response.status_code, 200, "Teacher should access Add Student")
        print("PASS: Teacher can access /admin/add_student")

        # 3. Test Add Teacher Access (Should be Blocked/Redirected)
        response = self.app.get('/admin/add_teacher', follow_redirects=True)
        # The logic redirects to dashboard with a flash message
        self.assertIn(b'Only Admins can add teachers', response.data, "Teacher should be blocked from Add Teacher")
        print("PASS: Teacher is blocked from /admin/add_teacher")

    def test_admin_permissions(self):
        self.login_as_admin()
        
        # Admin should access everything
        response = self.app.get('/admin/add_teacher')
        self.assertEqual(response.status_code, 200, "Admin should access Add Teacher")
        print("PASS: Admin can access /admin/add_teacher")

if __name__ == '__main__':
    unittest.main()

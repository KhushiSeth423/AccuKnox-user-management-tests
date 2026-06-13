\# AccuKnox User Management Tests



\## Project Overview



This project automates OrangeHRM User Management functionality using Playwright and Python.



\### Automated Test Scenarios



\* Login

\* Navigate to Admin Module

\* Add User

\* Search User

\* Edit User

\* Delete User



\### Tools Used



\* Python

\* Playwright

\* Pytest



\### Installation



pip install -r requirements.txt



playwright install



\### Execute Tests



python -m pytest Test/test\_login.py -v



python -m pytest Test/test\_admin\_navigation.py -v



python -m pytest Test/test\_add\_user.py -v



python -m pytest Test/test\_search\_user.py -v



python -m pytest Test/test\_edit\_user.py -v



python -m pytest Test/test\_delete\_user.py -v




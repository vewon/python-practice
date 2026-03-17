# Python Common Notes Collection

## How to create a Virtual Environment (.venv)

### WSL Ubuntu / Linux

1. Create the Virtual Environment

`python3 -m venv .venv`

2. Activate the Virtual Environment

`source .venv\Scripts\activate`

### Windows

1. Create a Virtual Environment

`python -m venv .venv`

2. Activate the Virtual Environment

For **Command Prompt**:

`.venv\Scripts\activate`

For **PowerShell**:

`.venv\Scripts\Activate.ps1`

### Continuation

3. Install Packages

`pip install package-name`

4. Deactivate Environment

`deactivate`

## How to freeze the Python's installed packages

1. Run the `pip freeze` command with redirection:

`pip freeze > requirements.txt`

2. Verify the contents

Open the newly created requirements.txt to verify if the versions are correct

3. Install the recorded dependencies on a new machine

`pip install -r requirements.txt`
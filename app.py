"""
Python has a large standered library with packages sush as random, os , time, math, 
There are some third party packages that need installed fisrt
This requires PIP (Package Installer for Python)
pip is Python's package manger - it allows devs to install, update, and remove thid-party packages
Most are distributed through Python Package Index (https://pypi.org)

Example 3rd party packeges commonly used:
Pygame (Game development with python)
Request (pulls data from the web)
Colorama (colors terminal)
PyQTS (Used for GUI- Grapical user interface)
Selenium (used for automating web browsing)
PIL (for imaging)


Pulling down a 3rd party library
In the terminal run: `pip install request
-This installs in the global envirement - NOT GOOD - could lead to conflicts (two versons of the same thing)

Globally -Bad - we don't want really want to do that.
Enter VENW
Venw allows each project to have it's own copy of python and maintains it's own Packages versions.
`python -m venv venv`
This will create a folder called venv
important: imiditaly .gitignore venv

Active the virtual enviroment
.\venv\Scripts\activate
You should see (venv) in front of your working directory

To stop working in venv, just type deactivates
"""

# requsts allows us to communicate with web servers
import requests
url = "https:// api.ducks.ects-cmp.com/ducks"

print(respose.statis_code)
#print(response.json)
for rec in data:
    print(f"{rec["name"]} | {rec["assembler"]}")


# Write a report that prints the names of the students and a list of all the duck names they own



from pyscript import display
from js import document

registration_form = document.querySelector("input[name='registration_form']:checked").value

if registration_form == 'blue_bears':
    display('Congratulations you are part of the Blue Bears!', target='output')
    Document.getElementById('image').innerHTML = "<img src='blue bears.png' height='300' width='300' alt='Blue Bears Logo' />"
    document.getElementById('image').innerHTML = "<img src='blue bears.png' height='300' width='300' alt='Blue Bears Logo' />"

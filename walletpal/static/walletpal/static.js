document.addEventListener('DOMContentLoaded', function () {
    // Add an event listener to the button with the ID 'myButton'
    var button = document.getElementById('myButton');
    if (button) {
        button.addEventListener('click', function () {
            alert('Button clicked!');
        });
    }
});

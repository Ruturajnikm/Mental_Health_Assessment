function sendMessage() {
    const message = document.getElementById('user-message').value;
    fetch('/chat', {
        method: 'POST',
        headers: {'Content-Type': 'application/x-www-form-urlencoded'},
        body: 'message=' + encodeURIComponent(message)
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById('chat-box').innerHTML += `<p><strong>You:</strong> ${message}</p>`;
        document.getElementById('chat-box').innerHTML += `<p><strong>Mood:</strong> ${data.mood}</p>`;
        document.getElementById('chat-box').innerHTML += `<p><strong>Recommendation:</strong> ${data.recommendation}</p>`;
        document.getElementById('user-message').value = '';
    });
}

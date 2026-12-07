let socket;

window.onload = () => {
    // Only establish WebSocket after login (on dashboard)
    socket = new WebSocket('ws://<your_server_ip>:5000');

    socket.onopen = () => {
        console.log("WebSocket connection established.");
    };

    socket.onmessage = (event) => {
        const data = JSON.parse(event.data);
        if (data.rfid_uid) {
            // Auto-fill the RFID UID input field
            document.getElementById('rfid_uid').value = data.rfid_uid;
        }
    };

    socket.onerror = (error) => {
        console.error("WebSocket error:", error);
    };
};

function fetchData() {
    const rfid_uid = document.getElementById('rfid_uid').value;
    const selected_table = document.getElementById('table').value;

    // Send data to server for fetching the relevant data from the database
    fetch('/fetch_data', {
        method: 'POST',
        body: JSON.stringify({ rfid_uid: rfid_uid, table: selected_table }),
        headers: { 'Content-Type': 'application/json' }
    })
    .then(response => response.json())
    .then(data => {
        // Display the fetched data
        document.getElementById('data-container').innerHTML = JSON.stringify(data);
    });
}

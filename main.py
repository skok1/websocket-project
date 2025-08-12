import json
from typing import Dict, Set
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
from fastapi.websockets import WebSocketState

app = FastAPI()
connections: Dict[str, Set[WebSocket]] = dict()

html = \
    """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>WebSocket Example</title>
    </head>
    <body>
        <h1>WebSocket Example</h1>
        <input type="text" id="inputText" placeholder="Type something...">
        <input type="text" id="inputUserId" placeholder="Provide your ID">
        <button id="submitButton">Submit</button>
        <div id="container"></div>

        <script>
            // Create a WebSocket connection to the server
            const socket = new WebSocket(`ws://127.0.0.1:8000/websocket/${userId}`);

            // Function to display messages on the web page
            function showMessage(message) {
                const messageContainer = document.getElementById('container');
                const messageElement = document.createElement('div');
                messageElement.textContent = message;
                messageContainer.appendChild(messageElement);
            }

            // Event handler for when the connection is established
            socket.addEventListener('open', (event) => {
                showMessage('Connected to server.');
            });

            // Event handler for receiving messages from the server
            socket.onmessage = (event) => {
                showMessage("You sent : " + event.data)
            }

            // Event handler for when the connection is closed
            socket.addEventListener('close', (event) => {
                showMessage('Connection closed.');
            });

            const inputText = document.getElementById("inputText");
            const submitButton = document.getElementById("submitButton");

            submitButton.addEventListener("click", function() {
                let status = false;
                const userId = inputUserId.value;
                if (userId.length > 0){
                    status = false;
                    inputText.disabled = status
                    inputUserId.disabled = !status

                    console.log(status);
                }
                const inputValue = inputText.value;
                const currentData = new Date();
                const timestampISO = currentData.toISOString();
                
                const resultValue = {
                    "userId": userId,
                    "data": inputValue,
                    "timestamp": timestampISO, 
                }
                socket.send(JSON.stringify(resultValue));
                console.log(typeof JSON.stringify(resultValue))
            });

        </script>
    </body>
    </html>
    """

# 1. Timestamp UTC
# 2. User ID (based on the auth)
# 3. Data (Message in JSON format)

# Identification of the users

# 1. Send the JWT token to the server
# 2. Get the user_id after decoding the JWT token

users = {
    "123": "Nikita",
    "122": "Anton",
    "111": "Ihor",
}

friends = {
    "123": ["122"],
    "122": ["111", "123"],
    "111": [],
}


@app.get("/")
async def get():
    return HTMLResponse(content=html)


@app.websocket("/websocket/{user_id}")
async def webhook(user_id: str, websocket: WebSocket):
    print(user_id)
    await websocket.accept()
    connections[user_id] = websocket
    try:
        while True:
            if websocket.client_state != WebSocketState.CONNECTED:
                print('Trying to connect again to the chat...')
            text = await websocket.receive_text()
            text_dict = json.loads(text)
            data, user_id = text_dict["data"], text_dict["userId"]
            print(text_dict)
            user_friends: list = friends.get(str(user_id))
            print('friends')
            print(user_friends)
            print("connections")
            print(connections.items())
            friends_connections = {v for k, v in connections.items() if k in user_friends}
            print(friends_connections)
            for connection in friends_connections:
                print("inside the loop")
                # if connection.get(user_id) != websocket:
                await connection.send_text(str(data))
                
    except WebSocketDisconnect:
        del connections[user_id]

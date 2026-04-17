import { useState } from "react";
import axios from "axios";

function Chat() {
  const [conversationId, setConversationId] = useState(null);
  const [message, setMessage] = useState("");
  const [chat, setChat] = useState([]);

  // ✅ Start chat
  const startChat = async () => {
    try {
      const res = await axios.post("http://127.0.0.1:8000/api/start/");
      setConversationId(res.data.conversation_id);
      alert("Chat started!");
    } catch (error) {
      console.log(error);
      alert("Error starting chat");
    }
  };

  // ✅ Send message
  const sendMessage = async () => {
    if (!conversationId) {
      alert("Please click 'Start Chat' first");
      return;
    }

    if (!message.trim()) {
      alert("Enter a message");
      return;
    }

    try {
      const res = await axios.post("http://127.0.0.1:8000/api/send/", {
        conversation_id: conversationId,
        message: message
      });

      setChat([
        ...chat,
        { role: "user", text: message },
        { role: "ai", text: res.data.reply }
      ]);

      setMessage("");
    } catch (error) {
      console.log(error.response?.data);
      alert("Error sending message");
    }
  };

  // ✅ Evaluate chat
  const evaluate = async () => {
    if (!conversationId) {
      alert("Start chat first!");
      return;
    }

    try {
      const res = await axios.post("http://127.0.0.1:8000/api/evaluate/", {
        conversation_id: conversationId
      });

      alert(JSON.stringify(res.data.evaluation));
    } catch (error) {
      console.log(error.response?.data);
      alert("Error evaluating chat");
    }
  };

  return (
    <div>
      <button onClick={startChat}>Start Chat</button>

      <div>
        {chat.map((msg, index) => (
          <p key={index}>
            <b>{msg.role}:</b> {msg.text}
          </p>
        ))}
      </div>

      <input
        value={message}
        onChange={(e) => setMessage(e.target.value)}
      />
      <button onClick={sendMessage}>Send</button>

      <button onClick={evaluate}>Evaluate</button>
    </div>
  );
}

export default Chat;
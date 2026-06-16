import { useState } from "react";
import api from "../services/api";
import MessageBubble from "./MessageBubble";

export default function ChatWindow() {
  const [message, setMessage] = useState("");

  const [messages, setMessages] = useState([
    {
      role: "assistant",
      text: "Welcome to ElectriFix AI 👋"
    }
  ]);

  const sendMessage = async () => {
    if (!message.trim()) return;

    const userMessage = {
      role: "user",
      text: message
    };

    setMessages((prev) => [...prev, userMessage]);

    try {
      const response = await api.post("/chat", {
        session_id: "frontend-user",
        message: message
      });

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          text: response.data.response
        }
      ]);

    } catch (error) {
      console.error(error);
    }

    setMessage("");
  };

  return (
    <div className="bg-slate-800 rounded-3xl shadow-xl p-5">

      <div className="h-[500px] overflow-y-auto mb-4">

        {messages.map((msg, index) => (
          <MessageBubble
            key={index}
            role={msg.role}
            text={msg.text}
          />
        ))}

      </div>

      <div className="flex gap-2">

        <input
          value={message}
          onChange={(e) =>
            setMessage(e.target.value)
          }
          placeholder="Type message..."
          className="flex-1 p-3 rounded-xl bg-slate-700 text-white"
        />

        <button
          onClick={sendMessage}
          className="bg-yellow-500 px-5 rounded-xl font-bold"
        >
          Send
        </button>

      </div>
    </div>
  );
}
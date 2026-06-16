export default function MessageBubble({ role, text }) {
  const isUser = role === "user";

  return (
    <div
      className={`flex mb-3 ${
        isUser ? "justify-end" : "justify-start"
      }`}
    >
      <div
        className={`max-w-md px-4 py-3 rounded-2xl ${
          isUser
            ? "bg-blue-600 text-white"
            : "bg-slate-700 text-white"
        }`}
      >
        {text}
      </div>
    </div>
  );
}
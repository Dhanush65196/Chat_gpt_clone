import { FormEvent, useEffect, useRef, useState } from "react";
import { fetchConversations, streamChat, type ConversationSummary, type Message } from "./api";

function newConversationId() {
  return crypto.randomUUID();
}

export default function App() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [conversationId, setConversationId] = useState(newConversationId);
  const [conversations, setConversations] = useState<ConversationSummary[]>([]);
  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    fetchConversations().then(setConversations).catch(() => undefined);
  }, []);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();
    const text = input.trim();
    if (!text || loading) return;

    const nextMessages: Message[] = [...messages, { role: "user", content: text }];
    setMessages(nextMessages);
    setInput("");
    setLoading(true);

    let assistant = "";
    setMessages([...nextMessages, { role: "assistant", content: "" }]);

    try {
      await streamChat(nextMessages, conversationId, (delta) => {
        assistant += delta;
        setMessages([...nextMessages, { role: "assistant", content: assistant }]);
      });
      fetchConversations().then(setConversations).catch(() => undefined);
    } catch (error) {
      const message = error instanceof Error ? error.message : "Something went wrong";
      setMessages([...nextMessages, { role: "assistant", content: message }]);
    } finally {
      setLoading(false);
    }
  }

  function startNewChat() {
    setMessages([]);
    setConversationId(newConversationId());
  }

  return (
    <div className="app">
      <aside className="sidebar">
        <button type="button" className="new-chat" onClick={startNewChat}>
          + New chat
        </button>
        <ul className="conversation-list">
          {conversations.map((c) => (
            <li key={c.id}>{c.title}</li>
          ))}
        </ul>
      </aside>

      <main className="chat">
        <header>
          <h1>ChatGPT Clone</h1>
        </header>

        <section className="messages">
          {messages.length === 0 && (
            <p className="empty">Ask anything to get started.</p>
          )}
          {messages.map((message, index) => (
            <article key={index} className={`message ${message.role}`}>
              <strong>{message.role === "user" ? "You" : "Assistant"}</strong>
              <p>{message.content}</p>
            </article>
          ))}
          <div ref={bottomRef} />
        </section>

        <form className="composer" onSubmit={handleSubmit}>
          <textarea
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Send a message…"
            rows={3}
            disabled={loading}
          />
          <button type="submit" disabled={loading || !input.trim()}>
            {loading ? "Thinking…" : "Send"}
          </button>
        </form>
      </main>
    </div>
  );
}

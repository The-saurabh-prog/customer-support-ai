'use client';

import axios from 'axios';
import { useEffect, useMemo, useState } from 'react';

export default function HomePage() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const sessionId = useMemo(() => {
    if (typeof window === 'undefined') return 'demo-session';
    const saved = window.localStorage.getItem('techmart-session-id');
    if (saved) return saved;
    const created = crypto.randomUUID();
    window.localStorage.setItem('techmart-session-id', created);
    return created;
  }, []);

  useEffect(() => {
    const loadHistory = async () => {
      try {
        const response = await axios.get(`http://localhost:8000/history/${sessionId}`);
        const history = response.data.messages || [];
        const mapped = history.map((item) => ({
          id: item._id,
          role: 'assistant',
          content: item.response,
          agents: item.agents_used || [],
        }));
        setMessages(mapped);
      } catch {
        // ignore for local dev
      }
    };

    loadHistory();
  }, [sessionId]);

  const sendMessage = async () => {
    const text = input.trim();
    if (!text || loading) return;

    const userMessage = { id: crypto.randomUUID(), role: 'user', content: text };
    setMessages((prev) => [...prev, userMessage]);
    setInput('');
    setLoading(true);

    try {
      const response = await axios.post('http://localhost:8000/chat', {
        session_id: sessionId,
        message: text,
      });
      const assistantMessage = {
        id: crypto.randomUUID(),
        role: 'assistant',
        content: response.data.response,
        agents: response.data.agents_used || [],
      };
      setMessages((prev) => [...prev, assistantMessage]);
    } catch (error) {
      setMessages((prev) => [
        ...prev,
        {
          id: crypto.randomUUID(),
          role: 'assistant',
          content: 'The support service is unavailable right now. Please try again in a moment.',
          agents: [],
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="min-h-screen bg-slate-950 p-4 text-slate-100">
      <div className="mx-auto flex h-[90vh] max-w-4xl flex-col rounded-2xl border border-slate-800 bg-slate-900 shadow-2xl">
        <header className="border-b border-slate-800 px-6 py-4">
          <h1 className="text-xl font-semibold">TechMart Support Chat</h1>
          <p className="text-sm text-slate-400">Multi-agent routing with billing, technical, and more.</p>
        </header>

        <section className="flex-1 space-y-3 overflow-y-auto px-6 py-4">
          {messages.map((message) => (
            <div key={message.id} className={`flex ${message.role === 'user' ? 'justify-end' : 'justify-start'}`}>
              <div className={`max-w-[75%] rounded-2xl px-4 py-3 ${message.role === 'user' ? 'bg-blue-600 text-white' : 'bg-slate-800 text-slate-100'}`}>
                {message.role === 'assistant' && message.agents && message.agents.length > 0 ? (
                  <div className="mb-2 text-xs font-semibold uppercase tracking-wide text-blue-300">
                    {message.agents.join(' + ').split(' ').map((word) => word.charAt(0).toUpperCase() + word.slice(1)).join(' ')}
                  </div>
                ) : null}
                <div className="whitespace-pre-wrap">{message.content}</div>
              </div>
            </div>
          ))}

          {loading ? (
            <div className="flex justify-start">
              <div className="rounded-2xl bg-slate-800 px-4 py-3 text-slate-200">Typing…</div>
            </div>
          ) : null}
        </section>

        <footer className="border-t border-slate-800 px-6 py-4">
          <div className="flex gap-2">
            <input
              value={input}
              onChange={(event) => setInput(event.target.value)}
              onKeyDown={(event) => {
                if (event.key === 'Enter') {
                  sendMessage();
                }
              }}
              placeholder="Type your support question..."
              className="flex-1 rounded-xl border border-slate-700 bg-slate-950 px-4 py-3 text-sm outline-none ring-0"
              disabled={loading}
            />
            <button
              onClick={sendMessage}
              className="rounded-xl bg-blue-600 px-4 py-3 text-sm font-semibold disabled:cursor-not-allowed disabled:opacity-60"
              disabled={loading}
            >
              Send
            </button>
          </div>
        </footer>
      </div>
    </main>
  );
}

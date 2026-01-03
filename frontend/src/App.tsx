import { useState } from 'react';
import axios from 'axios';
import { Send, Upload } from 'lucide-react';
import { cn } from './lib/utils';

interface Message {
  role: 'user' | 'assistant';
  content: string;
}

function App() {
  const [messages, setMessages] = useState<Message[]>([
    { role: 'assistant', content: 'Hello! I am your AI assistant. How can I help you today?' }
  ]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);

  const sendMessage = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!input.trim()) return;

    const userMessage: Message = { role: 'user', content: input };
    setMessages(prev => [...prev, userMessage]);
    setInput('');
    setLoading(true);

    try {
      const response = await axios.post('http://localhost:8000/api/v1/chat', {
        message: userMessage.content,
        // system_prompt can be added here if needed
      }, {
        headers: {
          'Authorization': 'Bearer dev-token' //TODO: edit this in prod to be wokos authentication
        }
      });

      const assistantMessage: Message = {
        role: 'assistant',
        content: response.data.response
      };
      setMessages(prev => [...prev, assistantMessage]);
    } catch (error) {
      console.error('Error sending message:', error);
      setMessages(prev => [...prev, { role: 'assistant', content: 'Sorry, I encountered an error. Please try again.' }]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex h-screen bg-gray-50">
      {/* Sidebar - specific to AI apps usually */}
      <div className="w-64 bg-white border-r border-gray-200 p-4 hidden md:block">
        <h1 className="text-xl font-bold mb-6 text-indigo-600">LLM Stack</h1>
        <button className="w-full flex items-center justify-center gap-2 px-4 py-2 border border-dashed border-gray-300 rounded-lg text-gray-600 hover:bg-gray-50 mb-4">
          <Upload size={18} />
          <span>Upload Document</span>
        </button>
        <div className="text-sm font-medium text-gray-500 mb-2">Recent Chats</div>
        <div className="space-y-2">
          <div className="p-2 bg-gray-100 rounded text-sm text-gray-700 truncate cursor-pointer">
            New Conversation
          </div>
        </div>
      </div>

      {/* Main Chat Area */}
      <div className="flex-1 flex flex-col">
        {/* Messages */}
        <div className="flex-1 overflow-y-auto p-4 space-y-4">
          {messages.map((msg, idx) => (
            <div
              key={idx}
              className={cn(
                "max-w-3xl mx-auto flex gap-4 p-4 rounded-lg",
                msg.role === 'assistant' ? "bg-white border border-gray-100" : ""
              )}
            >
              <div className={cn(
                "w-8 h-8 rounded-full flex items-center justify-center shrink-0",
                msg.role === 'assistant' ? "bg-indigo-100 text-indigo-600" : "bg-gray-200 text-gray-600"
              )}>
                {msg.role === 'assistant' ? 'AI' : 'U'}
              </div>
              <div className="flex-1 leading-relaxed text-gray-800">
                {msg.content}
              </div>
            </div>
          ))}
          {loading && (
            <div className="max-w-3xl mx-auto flex gap-4 p-4 rounded-lg bg-white border border-gray-100">
              <div className="w-8 h-8 rounded-full bg-indigo-100 text-indigo-600 flex items-center justify-center shrink-0">
                AI
              </div>
              <div className="flex-1 flex items-center gap-1">
                <span className="w-2 h-2 bg-gray-400 rounded-full animate-bounce"></span>
                <span className="w-2 h-2 bg-gray-400 rounded-full animate-bounce delay-75"></span>
                <span className="w-2 h-2 bg-gray-400 rounded-full animate-bounce delay-150"></span>
              </div>
            </div>
          )}
        </div>

        {/* Input Area */}
        <div className="p-4 bg-white border-t border-gray-200">
          <div className="max-w-3xl mx-auto">
            <form onSubmit={sendMessage} className="relative">
              <input
                type="text"
                value={input}
                onChange={(e) => setInput(e.target.value)}
                placeholder="Send a message..."
                className="w-full pl-4 pr-12 py-3 rounded-xl border border-gray-200 focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent shadow-sm"
              />
              <button
                type="submit"
                disabled={loading || !input.trim()}
                className="absolute right-2 top-2 p-1.5 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
              >
                <Send size={18} />
              </button>
            </form>
            <div className="text-center text-xs text-gray-400 mt-2">
              AI can make mistakes. Verify important information.
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default App

import { useState, useEffect, useRef } from 'react'
import './App.css'

function App() {
  const [astrologers, setAstrologers] = useState([])
  const [selectedAstrologer, setSelectedAstrologer] = useState(null)
  const [userQuery, setUserQuery] = useState('')
  const [chats, setChats] = useState([])
  const [currentChatId, setCurrentChatId] = useState(null)
  const [messages, setMessages] = useState([])
  const [loading, setLoading] = useState(false)
  const messagesEndRef = useRef(null)

  const API_URL = 'http://127.0.0.1:5000'

  // Auto-scroll to bottom when messages update
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages])
    const fetchAstrologers = async () => {
      try {
        const response = await fetch(`${API_URL}/astrologers`)
        const data = await response.json()
        setAstrologers(data.astrologers)
      } catch (error) {
        console.error('Error fetching astrologers:', error)
      }
    }

    const fetchChats = async () => {
      try {
        const response = await fetch(`${API_URL}/chats`)
        const data = await response.json()
        setChats(data.chats)
      } catch (error) {
        console.error('Error fetching chats:', error)
      }
    }
useEffect(() => {
    fetchAstrologers()
    fetchChats()
  }, [])

  // Handle sending message
  const handleSendMessage = async (e) => {
    e.preventDefault()

    if (!selectedAstrologer) {
      alert('Please select an astrologer')
      return
    }

    if (!userQuery.trim()) {
      alert('Please enter a question')
      return
    }

    setLoading(true)

    try {
      const response = await fetch(`${API_URL}/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          astrologer_name: selectedAstrologer,
          user_query: userQuery,
          chat_id: currentChatId,
        }),
      })

      const data = await response.json()

      if (response.ok) {
        // Add user message immediately
        setMessages((prev) => [
          ...prev,
          { role: 'user', content: userQuery },
        ])

        setCurrentChatId(data.chat_id)
        setUserQuery('')

        // Stream the assistant response word by word
        const words = data.assistant_response.split(' ')
        let displayedText = ''

        for (let i = 0; i < words.length; i++) {
          await new Promise((resolve) => setTimeout(resolve, 120)) // 120ms delay per word
          displayedText += (i === 0 ? '' : ' ') + words[i]

          setMessages((prev) => {
            const updated = [...prev]
            // Check if last message is assistant message
            if (updated.length > 0 && updated[updated.length - 1].role === 'assistant') {
              updated[updated.length - 1].content = displayedText
            } else {
              updated.push({ role: 'assistant', content: displayedText })
            }
            return updated
          })
        }

        // Refresh chat list
        const chatsResponse = await fetch(`${API_URL}/chats`)
        const chatsData = await chatsResponse.json()
        setChats(chatsData.chats)
      } else {
        alert('Error: ' + data.detail)
      }
    } catch (error) {
      console.error('Error:', error)
      alert('Failed to send message')
    } finally {
      setLoading(false)
    }
  }

  // Load chat history when clicking on a chat
  const loadChat = (chat) => {
    setSelectedAstrologer(chat.astrologer_name)
    setCurrentChatId(chat.id)
    setMessages(chat.messages)
  }

  // Delete a chat
  const deleteChat = async (chatId) => {
    try {
      const response = await fetch(`${API_URL}/chats/${chatId}`, {
        method: 'DELETE',
      })

      if (response.ok) {
        const newChats = chats.filter((chat) => chat.id !== chatId)
        setChats(newChats)

        if (currentChatId === chatId) {
          setCurrentChatId(null)
          setMessages([])
          setSelectedAstrologer(null)
        }
      }
    } catch (error) {
      console.error('Error deleting chat:', error)
    }
  }

  // Start new chat
  const newChat = () => {
    setCurrentChatId(null)
    setMessages([])
    setUserQuery('')
  }

  return (
    <div className="astrotalk-container">
      {/* Left Sidebar - Chat History */}
      <div className="sidebar">
        <h2>💬 Chat History</h2>
        <button className="new-chat-btn" onClick={newChat}>
          + New Chat
        </button>

        <div className="chat-list">
          {chats.length === 0 ? (
            <p className="no-chats">No chats yet. Start a new conversation!</p>
          ) : (
            chats.map((chat) => (
              <div
                key={chat.id}
                className={`chat-item ${currentChatId === chat.id ? 'active' : ''}`}
              >
                <div className="chat-item-content" onClick={() => loadChat(chat)}>
                  <div className="chat-astrologer">{chat.astrologer_name}</div>
                  <div className="chat-date">
                    {new Date(chat.updated_at).toLocaleDateString()}
                  </div>
                </div>
                <button
                  className="delete-btn"
                  onClick={() => deleteChat(chat.id)}
                  title="Delete chat"
                >
                  ✕
                </button>
              </div>
            ))
          )}
        </div>
      </div>

      {/* Right Content - Chat Interface */}
      <div className="main-content">
        {/* Header */}
        <div className="header">
          <h1>🌟 AstroTalk</h1>
          <p>Chat with the greatest astrologers powered by AI</p>
        </div>

        {/* Astrologer Selection */}
        {!currentChatId && (
          <div className="astrologer-selection">
            <h3>Select an Astrologer</h3>
            <div className="astrologer-grid">
              {astrologers.map((astro) => (
                <button
                  key={astro}
                  className={`astrologer-card ${
                    selectedAstrologer === astro ? 'selected' : ''
                  }`}
                  onClick={() => setSelectedAstrologer(astro)}
                >
                  {astro}
                </button>
              ))}
            </div>
          </div>
        )}

        {selectedAstrologer && currentChatId && (
          <div className="chat-header">
            <h2>Talking to: {selectedAstrologer}</h2>
          </div>
        )}

        {/* Messages Display */}
        <div className="messages-container">
          {messages.length === 0 && currentChatId ? (
            <div className="no-messages">No messages yet</div>
          ) : (
            messages.map((msg, idx) => (
              <div key={idx} className={`message ${msg.role}`}>
                <div className="message-role">
                  {msg.role === 'user' ? '👤 You' : '🔮 ' + selectedAstrologer}
                </div>
                <div className="message-content">{msg.content}</div>
              </div>
            ))
          )}
          <div ref={messagesEndRef} />
        </div>

        {/* Input Area */}
        {selectedAstrologer && (
          <form className="input-area" onSubmit={handleSendMessage}>
            <input
              type="text"
              placeholder="Ask your astrological question..."
              value={userQuery}
              onChange={(e) => setUserQuery(e.target.value)}
              disabled={loading}
            />
            <button type="submit" disabled={loading}>
              {loading ? '⏳ Loading...' : '📤 Send'}
            </button>
          </form>
        )}
      </div>
    </div>
  )
}

export default App

"use client"

import { useState, useRef, useEffect, useCallback } from "react"
import { ChatBubble } from "@/components/chat-bubble"
import { ChatInput } from "@/components/chat-input"
import { TypingIndicator } from "@/components/typing-indicator"
import { Heart } from "lucide-react"

interface Message {
id: string
role: "user" | "assistant"
content: string
}

function getSessionId(): string {
if (typeof window === "undefined") return ""

let id = localStorage.getItem("eira_session_id")

if (!id) {
id = crypto.randomUUID()
localStorage.setItem("eira_session_id", id)
}

return id
}

export function ChatContainer() {
const [messages, setMessages] = useState<Message[]>([])
const [isTyping, setIsTyping] = useState(false)
const scrollRef = useRef<HTMLDivElement>(null)

const scrollToBottom = useCallback(() => {
if (scrollRef.current) {
scrollRef.current.scrollTop = scrollRef.current.scrollHeight
}
}, [])

useEffect(() => {
scrollToBottom()
}, [messages, isTyping, scrollToBottom])

async function handleSend(content: string) {
  const userMessage: Message = {
    id: crypto.randomUUID(),
    role: "user",
    content: content,
  }

  setMessages((prev) => [...prev, userMessage])
  setIsTyping(true)

  try {
    const res = await fetch("http://127.0.0.1:8000/pucho", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    prompt: content,
  }),
})

    if (!res.ok) throw new Error("Failed to get response")

    const data = await res.json()
    console.log("Backend response:", data)

    const assistantMessage: Message = {
      id: crypto.randomUUID(),
      role: "assistant",
      content: data.response ?? "I'm here for you.",
    }

    setMessages((prev) => [...prev, assistantMessage])
  } catch (error) {
    const errorMessage: Message = {
      id: crypto.randomUUID(),
      role: "assistant",
      content:
        "I'm sorry, I'm having trouble connecting right now. Please try again in a moment.",
    }

    setMessages((prev) => [...prev, errorMessage])
  } finally {
    setIsTyping(false)
  }
}
return (
  <div className="flex h-dvh w-full flex-col items-center bg-background">
    
    {/* Header */}
    <header className="flex w-full max-w-2xl flex-col items-center px-4 pt-6 pb-2">
      <div className="flex items-center gap-2">
        <div className="flex h-9 w-9 items-center justify-center rounded-full bg-primary/15">
          <Heart className="h-4 w-4 text-primary" />
        </div>

        <h1 className="text-xl font-semibold tracking-tight text-foreground">
          Eira
        </h1>
      </div>

      <p className="mt-2 text-center text-xs leading-relaxed text-muted-foreground">
        Eira is an AI emotional support assistant. Not a substitute for
        professional help.
      </p>
    </header>

    {/* Chat area */}
    <div
      ref={scrollRef}
      className="flex w-full max-w-2xl flex-1 flex-col gap-3 overflow-y-auto px-4 py-4 scroll-smooth"
    >
      {messages.length === 0 && (
        <div className="flex flex-1 flex-col items-center justify-center gap-3 text-center">
          <div className="flex h-14 w-14 items-center justify-center rounded-full bg-primary/10">
            <Heart className="h-6 w-6 text-primary/70" />
          </div>

          <div>
            <p className="text-sm font-medium text-foreground">
              Hi, I'm Eira
            </p>

            <p className="mt-1 text-xs text-muted-foreground">
              Share what's on your mind. I'm here to listen.
            </p>
          </div>
        </div>
      )}

      {messages.map((msg) => (
        <ChatBubble key={msg.id} message={msg.content} role={msg.role} />
      ))}

      {isTyping && <TypingIndicator />}
    </div>

    {/* Input */}
    <div className="w-full max-w-2xl">
      <ChatInput onSend={handleSend} disabled={isTyping} />
    </div>

  </div>
)
}

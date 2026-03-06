"use client"

import { cn } from "@/lib/utils"

interface ChatBubbleProps {
  message: string
  role: "user" | "assistant"
}

export function ChatBubble({ message, role }: ChatBubbleProps) {
  const isUser = role === "user"

  return (
    <div
      className={cn(
        "flex w-full",
        isUser ? "justify-end" : "justify-start"
      )}
    >
      <div
        className={cn(
          "max-w-[80%] rounded-2xl px-4 py-3 text-sm leading-relaxed",
          isUser
            ? "bg-primary text-primary-foreground rounded-br-md"
            : "bg-card text-card-foreground border border-border rounded-bl-md shadow-sm"
        )}
      >
        {!isUser && (
          <span className="mb-1 block text-xs font-medium text-primary">
            Eira
          </span>
        )}
        <p className="whitespace-pre-wrap">{message}</p>
      </div>
    </div>
  )
}

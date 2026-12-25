import api from "../services/api";
import { useState } from "react";

import {
    Bot,
    Send,
    User,
    Sparkles,
    FileText,
    Plus,
    MessageCircle
} from "lucide-react";

import "./Chat.css";

function Chat() {

    const [input, setInput] = useState("");
    const [isLoading, setIsLoading] = useState(false);
    const [messages, setMessages] = useState([
        {
            id: 1,
            role: "assistant",
            text: "Hello! I'm your MediPath AI assistant. I can help you understand your medical reports and answer questions about your uploaded documents."
        }
    ]);

    const suggestedQuestions = [
        "Summarize my latest medical report",
        "What is my hemoglobin level?",
        "Explain my blood test results",
        "What are the important findings in my reports?"
    ];

    const handleSend = async (question = input) => {

        if (!question.trim()) return;

        const newMessage = {
            id: Date.now(),
            role: "user",
            text: question
        };

        setMessages((prev) => [...prev, newMessage]);

        setInput("");
        try {
            setIsLoading(true);

            const response = await api.post("/api/v1/chat/ask", {
                question: question
            });

            const aiMessage = {
                id: Date.now() + 1,
                role: "assistant",
                text: response.data.answer,
                sources: response.data.sources
            };

            setMessages((prev) => [...prev, aiMessage]);
        } catch (error) {
            console.error("CHAT API ERROR", error);

            setMessages((prev) => [
                ...prev,
                {
                    id: Date.now() + 1,
                    role: "assistant",
                    text: "Sorry, something went wrong. Please try again."
                }
            ]);
        } finally {
            setIsLoading(false);
        }
    };

    return (
        <div className="chat-page">

            {/* Chat Header */}
            <div className="chat-header">

                <div className="chat-header-left">

                    <div className="chat-bot-icon">
                        <Bot size={26} />
                    </div>

                    <div>
                        <h2>AI Health Assistant</h2>
                        <p>
                            Ask questions about your medical documents
                        </p>
                    </div>

                </div>

                <div className="ai-status">
                    <span></span>
                    AI Assistant
                </div>

            </div>


            {/* Chat Messages */}
            <div className="chat-messages">

                {messages.map((message) => (

                    <div
                        key={message.id}
                        className={`message-row ${message.role}`}
                    >

                        <div className="message-avatar">

                            {message.role === "assistant" ? (
                                <Bot size={21} />
                            ) : (
                                <User size={21} />
                            )}

                        </div>

                        <div className="message-content">

                            <span className="message-sender">
                                {message.role === "assistant"
                                    ? "MediPath AI"
                                    : "You"}
                            </span>

                            <div className="message-bubble">
                                {message.text}
                            </div>

                            {/* Source Documents */}
                            {message.role === "assistant" && message.sources?.length > 0 && (

                                <div className="message-sources">
                                    
                                    <h4>
                                        <FileText size={16} />
                                        Sources
                                    </h4>

                                    {message.sources.map((source, index) => (

                                        <div className="source-item" key={index}>

                                            <FileText size={15} />

                                            <div> 
                                                <p>{source.document_name}</p>
                                                <span>Page {source.page_number}</span>
                                            </div>
                                         
                                        </div>
                                    ))}
                                </div>
                            )}

                        </div>

                    </div>

                ))}

                {isLoading && (
                    <div className="message assistant">
                        <div className="message-bubble">
                            <span>Thinking...</span>
                        </div>    
                    </div>
                )}

            </div>


            {/* Suggested Questions */}
            {messages.length === 1 && (

                <div className="suggested-section">

                    <div className="suggested-heading">
                        <Sparkles size={17} />
                        <h3>Suggested Questions</h3>
                    </div>

                    <div className="suggested-questions">

                        {suggestedQuestions.map((question, index) => (

                            <button
                                key={index}
                                onClick={() => handleSend(question)}
                            >
                                <MessageCircle size={16} />
                                {question}
                            </button>

                        ))}

                    </div>

                </div>

            )}


            {/* Message Input */}
            <div className="chat-input-section">

                <div className="chat-input-box">

                    <button className="chat-attach-button">
                        <Plus size={21} />
                    </button>

                    <input
                        type="text"
                        placeholder="Ask anything about your medical reports..."
                        value={input}
                        onChange={(e) => setInput(e.target.value)}
                        onKeyDown={(e) => {
                            if (e.key === "Enter") handleSend();
                        }}
                    />

                    <button
                        className="chat-send-button"
                        onClick={() => handleSend()}
                        disabled={!input.trim() || isLoading}
                        
                    >
                        <Send size={19} />
                    </button>

                </div>

                <p className="chat-disclaimer">
                    AI-generated information is for educational purposes
                    only. Always consult your healthcare professional.
                </p>

            </div>

        </div>
    );
}

export default Chat;
"use client";
import { useState } from "react";
export default function ChatAreaPage({ chat, setChats}) {
  const [sendMessage, setsendMessage] = useState("");
  const [receiveMessage,setReceiveMessage]=useState("");
  const handleSendMessage = () => {
    if (sendMessage.trim() !== "") {
      setChats([...chat, sendMessage]);
      setsendMessage("");
    }
  };
  const handleReceiveMessage=()=>{
        if (message.trim() !== "") {
          setChats([...chat, receiveMessage]);
          setReceiveMessage("");
         }
  };
  return (
    <div className="bg-white h-screen flex flex-col">
      <div className="sticky top-0 bg-white z-10 flex justify-between items-center p-2 border-b border-gray-300">
        <h4 className="text-2xl font-bold text-black">Chat-AI</h4>
      </div>
      <div className="flex-1 p-4 overflow-y-auto space-y-3 scrollbar-custom">
       {chat.map((msg,index) => (
      <div key={index} className="flex">
        <div className="bg-gray-200 p-3 rounded-xl shadow max-w-xs">
          <p className="text-gray-700 text-sm">{msg}</p>
        </div>
        </div>
        ))}
        {/* <div className="flex justify-end">
          <div className="bg-blue-500 text-white p-3 rounded-xl shadow max-w-xs">
            <p className="text-sm">I'm good, thanks!</p>
          </div>
        </div> */}
          </div>
      <div className="p-4">
        <div className="flex items-center border border-gray-300 bg-gray-200 rounded-full px-4 py-4 shadow-md">
          <input
            type="text"
            placeholder="Ask anything..."
            className="flex-1 bg-transparent outline-none text-gray-700 placeholder-gray-500"
            value={sendMessage}
            onChange={(e) => setsendMessage(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter") handleSendMessage();
            }}
          />
          <button
            onClick={ handleSendMessage}
            disabled={sendMessage.trim() === ""}
            className="ml-2 text-black-600 font-bold hover:text-black-800 cursor-pointer"
          >
            Send
          </button>
        </div>
      </div>
    </div>
  );
}

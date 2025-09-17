"use client";
import {useState} from "react";
import ChatAreaPage from "./chatArea";
export default function SidebarPage() {
const [newChat, setChats] = useState([]);
const [chatList,setChatsList]=useState([]);  
   const handleNewChat = () => {
    setChats([]);
  };  
return (
    <div className="flex">
      <div className="border-r-2 border-gray-300 overflow-y-auto w-[26%] h-screen bg-white-700 p-6 flex flex-col scrollbar-custom">
        <div className="sticky top-0 bg-white z-10 flex justify-between items-center p-2 border-b border-gray-300">
          <h4 className="text-2xl font-bold text-black">Chat-AI</h4>
          <button onClick={ handleNewChat}
            aria-label="Start a new chat"
            className="flex items-center gap-2 text-sm font-medium text-black hover:text-gray-800 cursor-pointer"
          >
            ➕ New Chat
          </button>
        </div>
        <div className="mt-6 flex items-center w-full border border-gray-300 rounded-full px-4 py-2 shadow-sm">
          <input
            type="text"
            placeholder="Search..."
            className="flex-1 bg-transparent outline-none text-gray-700 placeholder-gray-400"
          />
        </div>
        <p className="mt-4 text-lg font-semibold text-black">Chats</p>
        <div className="mt-4 flex-1 divide-gray-300 space-y-2 scrollbar-thin scrollbar-thumb-gray-400 scrollbar-track-gray-100">
        <div className="p-3 bg-gray-200 hover:bg-gray-300 cursor-pointer rounded-lg">
        <p className="text-sm text-gray-600">you chat list...</p>
        </div>
        </div>
      </div>
        <div className="ml-3 w-[73%]">
          <ChatAreaPage chat={newChat} setChats={setChats}/>
        </div>
    </div>
  );
}

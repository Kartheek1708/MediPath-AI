import { BrowserRouter, Routes, Route, Navigate} from "react-router-dom";

import {useState} from "react";
import Dashboard  from "./pages/Dashboard";
import Documents from "./pages/Documents";
import Chat from "./pages/Chat";
import Sidebar from "./components/Sidebar";
import Navbar from "./components/Navbar";
import "./App.css";

function App() {
  const [isSidebarOpen, setIsSidebarOpen] = useState(false);
  return (
    <BrowserRouter>
    <div className="app-layout">
      <Sidebar 
      isOpen={isSidebarOpen}
      closeSidebar={() => setIsSidebarOpen(false)}
      />

      <div className="main-section">

        <Navbar
        toggleSidebar={() => setIsSidebarOpen(!isSidebarOpen)}
        />

        <main className="main-content">
          <Routes>
            <Route path="/" element={<Navigate to="/dashboard" />} />

            <Route path="/dashboard" element={<Dashboard />} />

            <Route path="/documents" element={<Documents />} />

            <Route path="/chat" element={<Chat />}/>
          </Routes>
        </main>
      </div>
    </div>
    </BrowserRouter>
  )
}

export default App;
import { NavLink } from "react-router-dom";

import {
    LayoutDashboard,
    FileText,
    MessageCircle,
    Settings,
    LogOut,
    X,
    HeartPulse
} from "lucide-react";

import "./Sidebar.css";

function Sidebar({ isOpen, closeSidebar }) {
    return (
        <aside className={`sidebar ${isOpen ? "sidebar-open" : ""}`}>

            {/* Logo */}
            <div className="sidebar-logo">

                <div className="logo-icon">
                    <HeartPulse size={32} />
                </div>

                <div className="logo-text">
                    <h2>MediPath AI</h2>
                    <p>Your Health, Simplified</p>
                </div>

                <button className="close-sidebar" onClick={closeSidebar}>
                    <X size={24} />
                </button>

            </div>

            {/* Navigation */}
            <nav className="side-menu">

                <NavLink
                    to="/dashboard"
                    className="nav-link"
                    onClick={closeSidebar}
                >
                    <LayoutDashboard size={21} />
                    <span>Dashboard</span>
                </NavLink>

                <NavLink
                    to="/documents"
                    className="nav-link"
                    onClick={closeSidebar}
                >
                    <FileText size={21} />
                    <span>My Documents</span>
                </NavLink>

                <NavLink
                    to="/chat"
                    className="nav-link"
                    onClick={closeSidebar}
                >
                    <MessageCircle size={21} />
                    <span>AI Assistant</span>
                </NavLink>

            </nav>

            {/* Bottom Navigation */}
            <div className="sidebar-bottom">

                <button className="nav-link">
                    <Settings size={21} />
                    <span>Settings</span>
                </button>

                <button className="nav-link logout-link">
                    <LogOut size={21} />
                    <span>Logout</span>
                </button>

            </div>

        </aside>
    );
}

export default Sidebar;
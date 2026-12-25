import {
    Bell,
    UserCircle,
    Menu,
    ChevronDown,
    Search
} from "lucide-react";

import "./Navbar.css";

function Navbar({ toggleSidebar }) {
    return (
        <header className="navbar">

            {/* Left Section */}
            <div className="navbar-left">

                <button
                    className="menu-button"
                    onClick={toggleSidebar}
                >
                    <Menu size={23} />
                </button>

                <div className="navbar-heading">
                    <h3>Welcome to MediPath AI</h3>
                    <p>Your personal healthcare assistant</p>
                </div>

            </div>

            {/* Right Section */}
            <div className="navbar-actions">

                <div className="navbar-search">
                    <Search size={18} />
                    <input
                        type="text"
                        placeholder="Search..."
                    />
                </div>

                <button className="notification-button">
                    <Bell size={21} />
                    <span className="notification-dot"></span>
                </button>

                <div className="profile-section">

                    <div className="profile-avatar">
                        <UserCircle size={27} />
                    </div>

                    <div className="profile-info">
                        <h4>My Profile</h4>
                        <p>Patient Account</p>
                    </div>

                    <ChevronDown size={17} className="profile-arrow" />

                </div>

            </div>

        </header>
    );
}

export default Navbar;
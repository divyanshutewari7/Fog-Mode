
import { useState } from "react";
import {
  Menu,
  Bell,
  ChevronDown,
  User,
  Settings,
  LogOut
} from "lucide-react";

function Navbar({ activePage, setMenuOpen }) {
  const [showNotifications, setShowNotifications] =
    useState(false);

  const [showProfile, setShowProfile] =
    useState(false);

  const notifications = [
    {
      id: 1,
      title: "Train Delay Alert",
      message: "Check your train's latest running status."
    },
    {
      id: 2,
      title: "Alternate Train",
      message: "Check available alternate train options."
    }
  ];

  return (
    <header className="top-header">

      <div className="mobile-header">
        <button
          onClick={() => setMenuOpen(true)}
          aria-label="Open menu"
        >
          <Menu size={21} />
        </button>
      </div>

      <div>
        <div className="breadcrumb">
          FOG MODE / {activePage.toUpperCase()}
        </div>

        <h1>
          {activePage === "Home"
            ? "Good afternoon, Traveler!"
            : activePage}
        </h1>

        <p>
          {activePage === "Home"
            ? "Plan your journey. Stay ahead of delays."
            : "Manage your railway connections."}
        </p>
      </div>

      <div className="header-actions">

        {/* Notifications */}
        <div className="navbar-dropdown">
          <button
            className="notification-button"
            onClick={() => {
              setShowNotifications(!showNotifications);
              setShowProfile(false);
            }}
            aria-label="Notifications"
          >
            <Bell size={18} />
            <span />
          </button>

          {showNotifications && (
            <div className="dropdown-panel">
              <h3>Notifications</h3>

              {notifications.map((item) => (
                <div key={item.id} className="notification-item">
                  <strong>{item.title}</strong>
                  <p>{item.message}</p>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* User Profile */}
        <div className="navbar-dropdown">
          <button
            className="header-user"
            onClick={() => {
              setShowProfile(!showProfile);
              setShowNotifications(false);
            }}
            aria-label="User profile menu"
          >
            <div className="profile-avatar">D</div>
            <span>USER</span>
            <ChevronDown size={15} />
          </button>

          {showProfile && (
            <div className="dropdown-panel profile-dropdown">
              <button>
                <User size={16} /> My Profile
              </button>

              <button>
                <Settings size={16} /> Settings
              </button>

              <button>
                <LogOut size={16} /> Logout
              </button>
            </div>
          )}
        </div>

      </div>
    </header>
  );
}

export default Navbar;

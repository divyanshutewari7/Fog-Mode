
import {
  TrainFront,
  House,
  Clock,
  Bell,
  Settings as SettingsIcon,
  X,
  MapPin
} from "lucide-react";

const navigation = [
  { name: "Home", icon: House },
  { name: "My Trips", icon: Clock },
  { name: "Alerts", icon: Bell },
  { name: "Settings", icon: SettingsIcon }
];

function Sidebar({
  activePage,
  setActivePage,
  menuOpen,
  setMenuOpen
}) {
  return (
    <aside className={`sidebar ${menuOpen ? "sidebar-open" : ""}`}>
      <button
        className="close-menu"
        onClick={() => setMenuOpen(false)}
      >
        <X size={20} />
      </button>

      <div className="brand">
        <div className="brand-logo">
          <TrainFront size={27} />
        </div>

        <h2>Fog Mode<span>.</span></h2>
        <p>Your Smart Train Connection Assistant</p>
      </div>

      <p className="nav-label">MENU</p>

      <nav>
        {navigation.map(({ name, icon: Icon }) => (
          <button
            key={name}
            className={`nav-item ${
              activePage === name ? "active" : ""
            }`}
            onClick={() => {
              setActivePage(name);
              setMenuOpen(false);
            }}
          >
            <Icon size={18} />
            {name}
          </button>
        ))}
      </nav>

      <div className="sidebar-illustration">
        <TrainFront size={44} />
        <div className="railway-line" />
        <MapPin size={20} />
        <p>EVERY CONNECTION<br />MATTERS</p>
      </div>

      <div className="profile">
        <div className="profile-avatar">D</div>

        <div>
          <strong>Divyanshu T.</strong>
          <span>Traveler</span>
        </div>

        <span className="online-dot" />
      </div>
    </aside>
  );
}

export default Sidebar;

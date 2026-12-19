
import { useState } from "react";
import {
  Settings,
  Bell,
  Moon,
  Sun,
  Train,
  User,
  Save
} from "lucide-react";

function SettingsPage() {
  const [settings, setSettings] = useState({
    name: "",
    email: "",
    notifications: true,
    delayAlerts: true,
    alternateTrainAlerts: true,
    darkMode: false,
    preferredClass: "Sleeper"
  });

  const handleChange = (key, value) => {
    setSettings((prev) => ({
      ...prev,
      [key]: value
    }));
  };

  const handleSave = () => {
    localStorage.setItem(
      "travelSettings",
      JSON.stringify(settings)
    );

    alert("Settings saved successfully!");
  };

  return (
    <section className="panel">
      <div className="heading-icon">
        <Settings size={25} />
      </div>

      <h2>Settings</h2>
      <p>Manage your travel preferences and notifications.</p>

      <div className="settings-section">
        <h3><User size={18} /> Profile Settings</h3>

        <input
          type="text"
          placeholder="Enter your name"
          value={settings.name}
          onChange={(e) =>
            handleChange("name", e.target.value)
          }
        />

        <input
          type="email"
          placeholder="Enter your email"
          value={settings.email}
          onChange={(e) =>
            handleChange("email", e.target.value)
          }
        />
      </div>

      <div className="settings-section">
        <h3><Bell size={18} /> Notifications</h3>

        {[
          ["notifications", "Enable Notifications"],
          ["delayAlerts", "Train Delay Alerts"],
          ["alternateTrainAlerts", "Alternate Train Alerts"]
        ].map(([key, label]) => (
          <label key={key}>
            <input
              type="checkbox"
              checked={settings[key]}
              onChange={(e) =>
                handleChange(key, e.target.checked)
              }
            />
            {label}
          </label>
        ))}
      </div>

      <div className="settings-section">
        <h3><Train size={18} /> Travel Preferences</h3>

        <select
          value={settings.preferredClass}
          onChange={(e) =>
            handleChange("preferredClass", e.target.value)
          }
        >
          <option value="Sleeper">Sleeper</option>
          <option value="3AC">3 AC</option>
          <option value="2AC">2 AC</option>
          <option value="1AC">1 AC</option>
        </select>
      </div>

      <div className="settings-section">
        <h3>
          {settings.darkMode
            ? <Moon size={18} />
            : <Sun size={18} />}
          Appearance
        </h3>

        <label>
          <input
            type="checkbox"
            checked={settings.darkMode}
            onChange={(e) =>
              handleChange("darkMode", e.target.checked)
            }
          />
          Enable Dark Mode
        </label>
      </div>

      <button onClick={handleSave}>
        <Save size={17} /> Save Settings
      </button>
    </section>
  );
}

export default SettingsPage;

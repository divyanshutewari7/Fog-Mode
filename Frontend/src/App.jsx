
import { useState } from "react";

import Sidebar from "./components/sidebar";
import Navbar from "./components/Navbar";

import Home from "./pages/Home";
import MyTrip from "./pages/MyTrip";
import Alerts from "./pages/Alerts";
import Settings from "./pages/Settings";

import Footer from "./components/Footer";

import "./styles/global.css";
import "./styles/App.css";

function App() {
  const [activePage, setActivePage] = useState("Home");
  const [menuOpen, setMenuOpen] = useState(false);

  const handlePageChange = (page) => {
    setActivePage(page);
    setMenuOpen(false);
  };

  const renderPage = () => {
    switch (activePage) {
      case "Home":
        return <Home />;

      case "My Trips":
        return <MyTrip />;

      case "Alerts":
        return <Alerts />;

      case "Settings":
        return <Settings />;

      default:
        return <Home />;
    }
  };

  return (
    <div className="app-layout">

      {menuOpen && (
        <div
          className="mobile-overlay"
          onClick={() => setMenuOpen(false)}
        />
      )}

      <Sidebar
        activePage={activePage}
        setActivePage={handlePageChange}
        menuOpen={menuOpen}
        setMenuOpen={setMenuOpen}
      />

      <main className="main-content">

        <Navbar
          activePage={activePage}
          setMenuOpen={setMenuOpen}
        />

        <div className="page-content" key={activePage}>
          {renderPage()}
        </div>

        <Footer />

      </main>
    </div>
  );
}

export default App;

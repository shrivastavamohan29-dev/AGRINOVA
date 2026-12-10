import { BrowserRouter, Routes, Route } from "react-router-dom";
import Navbar from "./components/layout/Navbar";

import Home from "./pages/Home";
import Marketplace from "./pages/Marketplace";
import AIFarming from "./pages/AIFarming";
import SellProduce from "./pages/SellProduce";
import FindBuyers from "./pages/FindBuyers";
import Market from "./pages/Market";
import Learning from "./pages/Learning";
import Storage from "./pages/Storage";
import Login from "./pages/Login";
import Register from "./pages/Register";
import FarmerDashboard from "./pages/FarmerDashboard";

function App() {
  return (
    <BrowserRouter>
      <Navbar />

      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/marketplace" element={<Marketplace />} />
        <Route path="/ai-farming" element={<AIFarming />} />
        <Route path="/sell-produce" element={<SellProduce />} />
        <Route path="/find-buyers" element={<FindBuyers />} />
        <Route path="/market" element={<Market />} />
        <Route path="/learning" element={<Learning />} />
        <Route path="/storage" element={<Storage />} />
        <Route path="/login" element={<Login />} />
        <Route path="/register" element={<Register />} />
        <Route path="/farmer-dashboard" element={<FarmerDashboard />} />

        <Route
          path="/schemes"
          element={
            <div style={{ padding: "80px", textAlign: "center" }}>
              <h1>🛡️ AgriNexa Scheme Guard</h1>
              <p>Government Scheme Verification</p>
            </div>
          }
        />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
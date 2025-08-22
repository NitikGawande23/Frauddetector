import { useState } from "react";
import Login from "./components/Login";
import PaymentForm from "./components/PaymentForm";
import OTPVerification from "./components/OTPVerification";

function App() {
  const [email, setEmail] = useState("");
  const [fraudData, setFraudData] = useState(null);

  if(!email) return <Login onLogin={setEmail} />;
  if(fraudData?.fraud) return <OTPVerification email={email} onVerified={()=>setFraudData(null)} />;
  return <PaymentForm email={email} setFraudData={setFraudData} />;
}

export default App;

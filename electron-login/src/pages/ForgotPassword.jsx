import { useState } from "react";
import { forgotPassword as apiForgotPassword } from "../api/auth";

export default function ForgotPassword() {
  const [email, setEmail] = useState("");
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const res = await apiForgotPassword(email);
      if (res.detail === "Reset email sent") {
        setMessage("Check your email for reset link!");
        setError("");
      } else {
        setError(res.detail || "Failed to send reset email");
      }
    } catch (err) {
      setError("Server error");
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-100">
      <form onSubmit={handleSubmit} className="bg-white p-8 rounded shadow-md w-96">
        <h2 className="text-2xl font-bold mb-6 text-center">Forgot Password</h2>
        {error && <p className="text-red-500 mb-4">{error}</p>}
        {message && <p className="text-green-500 mb-4">{message}</p>}
        <input type="email" placeholder="Email" value={email} onChange={(e) => setEmail(e.target.value)} className="w-full p-3 mb-4 border rounded" required />
        <button type="submit" className="w-full p-3 bg-yellow-600 text-white rounded hover:bg-yellow-700">Send Reset Link</button>
      </form>
    </div>
  );
}

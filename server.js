// Import packages
const express = require("express");
const http = require("http");
const cors = require("cors");
const socketio = require("socket.io");

// Create app and server
const app = express();
const server = http.createServer(app);
const io = socketio(server, {
  cors: {
    origin: "*", // Allow all origins for now (we'll secure it later)
  },
});

// Middleware
app.use(cors());
app.use(express.json()); // Allow JSON body parsing

// Test route
app.get("/", (req, res) => {
  res.send("Welcome to Zecord Server! 🚀");
});

// Socket.io connection
io.on("connection", (socket) => {
  console.log("New user connected: " + socket.id);

  socket.on("disconnect", () => {
    console.log("User disconnected: " + socket.id);
  });
});

// Start server
const PORT = process.env.PORT || 5000;
server.listen(PORT, () => {
  console.log(`Server running on port ${PORT} 🚀`);
});

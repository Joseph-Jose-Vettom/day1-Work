/**
 * Electron main process entrypoint.
 * Creates the application window and loads either the Vite dev server
 * (when ELECTRON_START_URL is set) or the built HTML file.
 */
import { app, BrowserWindow } from "electron";
import path from "path";
import { fileURLToPath } from "url";

function createWindow() {
  const win = new BrowserWindow({
    width: 800,
    height: 600,
    webPreferences: {
      nodeIntegration: true,
      contextIsolation: false,
    },
  });

  // Load Vite dev server in development
  if (process.env.ELECTRON_START_URL) {
    win.loadURL(process.env.ELECTRON_START_URL);
  } else {
    // Load built React app
    win.loadFile(path.join(__dirname, "dist/index.html"));
  }
}

app.whenReady().then(createWindow);

app.on("window-all-closed", () => {
  if (process.platform !== "darwin") app.quit();
});

app.on("activate", () => {
  if (BrowserWindow.getAllWindows().length === 0) createWindow();
});

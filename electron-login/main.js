const { app, BrowserWindow, ipcMain } = require('electron');
const path = require('path');
const keytar = require('keytar');

const SERVICE_NAME = 'electron-login-app';

function createWindow() {
  const win = new BrowserWindow({
    width: 800,
    height: 600,
    webPreferences: {
      preload: path.join(__dirname, 'preload.js'),
      contextIsolation: true,
       nodeIntegration: false, 
    },
  });

  win.loadURL('http://localhost:5173'); // React dev server
}

ipcMain.handle('store-token', async (_, token) => {
  await keytar.setPassword(SERVICE_NAME, 'refresh-token', token);
});

ipcMain.handle('get-token', async () => {
  return await keytar.getPassword(SERVICE_NAME, 'refresh-token');
});

ipcMain.handle('logout', async () => {
  await keytar.deletePassword(SERVICE_NAME, 'refresh-token');
});

app.whenReady().then(createWindow);

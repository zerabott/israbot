# 🚀 Deploy Your Telegram Bot to Render (Free 24/7 Hosting)

## 📋 **Prerequisites**
- GitHub account
- Render account (free)
- Your bot token and configuration details

---

## 🔧 **Step 1: Prepare Your Repository**

### 1.1 Create GitHub Repository
1. Go to [GitHub.com](https://github.com) and sign in
2. Click "New repository" (green button)
3. Name it: `telegram-confession-bot`
4. Set to **Public** (required for free Render hosting)
5. Don't initialize with README (we'll upload existing files)
6. Click "Create repository"

### 1.2 Upload Your Bot Files
You have two options:

**Option A: Using GitHub Web Interface**
1. In your new repository, click "uploading an existing file"
2. Drag and drop all files from your `bott` folder
3. Write commit message: "Initial bot upload"
4. Click "Commit changes"

**Option B: Using Git Commands** (if you have Git installed)
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOURUSERNAME/telegram-confession-bot.git
git branch -M main
git push -u origin main
```

---

## ☁️ **Step 2: Set Up Render Account**

### 2.1 Create Render Account
1. Go to [render.com](https://render.com)
2. Click "Get Started for Free"
3. Sign up with your GitHub account (recommended)
4. Verify your email if required

### 2.2 Connect GitHub Repository
1. In Render dashboard, click "New +"
2. Select "Background Worker" (not Web Service)
3. Click "Connect" next to your GitHub account
4. Find and select your `telegram-confession-bot` repository
5. Click "Connect"

---

## ⚙️ **Step 3: Configure Render Service**

### 3.1 Basic Settings
- **Name**: `telegram-confession-bot`
- **Environment**: `Python 3`
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `python bot.py`

### 3.2 Environment Variables (CRITICAL STEP)
Click "Advanced" and add these environment variables:

| Key | Value | Description |
|-----|-------|-------------|
| `BOT_TOKEN` | `YOUR_ACTUAL_BOT_TOKEN` | Get from @BotFather |
| `CHANNEL_ID` | `YOUR_CHANNEL_ID` | Your channel ID (negative number) |
| `BOT_USERNAME` | `your_bot_username` | Without @ symbol |
| `ADMIN_ID_1` | `YOUR_TELEGRAM_USER_ID` | Your Telegram user ID |
| `DB_PATH` | `confessions.db` | Database file name |
| `LOG_LEVEL` | `INFO` | Logging level |
| `PYTHON_VERSION` | `3.11` | Python version |

### 3.3 Additional Admin IDs (if needed)
- `ADMIN_ID_2` = Second admin's user ID
- `ADMIN_ID_3` = Third admin's user ID
- etc.

---

## 🗄️ **Step 4: Database Configuration**

### Option A: SQLite (Simple, Recommended for Start)
- Keep `DB_PATH=confessions.db` 
- Your bot will create and manage the database automatically
- **Limitation**: Data resets if service restarts

### Option B: PostgreSQL (Persistent, Recommended for Production)
1. In Render, create a new PostgreSQL database:
   - Click "New +" → "PostgreSQL"
   - Name: `confession-bot-db`
   - Leave other settings as default
   - Click "Create Database"

2. Add to your bot's environment variables:
   - `DATABASE_URL` = The connection string from your PostgreSQL database
   - Update your bot code to use PostgreSQL instead of SQLite

---

## 🚀 **Step 5: Deploy Your Bot**

### 5.1 Start Deployment
1. Review all settings
2. Click "Create Background Worker"
3. Render will start building your bot
4. Watch the deployment logs for any errors

### 5.2 Monitor Deployment
- **Build time**: Usually 2-5 minutes
- **Status**: Should show "Live" when successful
- **Logs**: Check for any error messages

---

## 🎯 **Step 6: Verify Deployment**

### 6.1 Check Bot Status
1. Open Telegram
2. Go to your bot chat
3. Send `/start` command
4. Verify bot responds correctly

### 6.2 Test Key Features
- Submit a test confession
- Check if admins receive approval notifications
- Test the cancel button we just added
- Verify database persistence

---

## 🔄 **Step 7: Automatic Updates**

### 7.1 Set Up Auto-Deploy
1. In Render service settings
2. Go to "Settings" tab
3. Ensure "Auto-Deploy" is enabled
4. Now every time you push to GitHub, Render will auto-update your bot!

### 7.2 Update Process
```bash
# Make changes to your code locally
git add .
git commit -m "Your update description"
git push origin main
# Render automatically deploys the changes!
```

---

## 🚨 **Important Notes**

### ⚠️ **Free Tier Limitations**
- **750 hours/month** free runtime
- Service **sleeps after 15 minutes** of inactivity
- **Automatic wake-up** when users interact with bot
- **Build minutes**: 500 minutes/month

### 💡 **Keeping Bot Alive (Optional)**
To prevent sleeping, you can:
1. Use a free uptime monitoring service like UptimeRobot
2. Ping your bot every 10 minutes
3. Or upgrade to paid plan for always-on hosting

### 🔐 **Security Checklist**
- ✅ Never commit `.env` file with real secrets
- ✅ Use environment variables for all sensitive data
- ✅ Set repository to private if it contains any secrets
- ✅ Regularly rotate bot token if compromised

---

## 🆘 **Troubleshooting**

### Common Issues:

**1. Bot doesn't start**
- Check environment variables are set correctly
- Verify BOT_TOKEN is valid
- Check deployment logs for error messages

**2. Database errors**
- Ensure DB_PATH is set correctly
- Check file permissions
- Consider using PostgreSQL for persistence

**3. Build failures**
- Verify requirements.txt has correct dependencies
- Check Python version compatibility
- Review build logs for specific errors

**4. Bot goes offline**
- Normal for free tier (sleeps after 15 min inactivity)
- Users interacting will wake it up automatically
- Consider paid plan for always-on hosting

---

## 🎉 **Success!**

Your Telegram confession bot is now hosted 24/7 on Render for free! 

**Next Steps:**
1. Monitor the deployment logs
2. Test all bot functions
3. Share your bot with users
4. Consider upgrading to paid hosting if you exceed free limits

**Need Help?**
- Check Render documentation
- Monitor deployment logs
- Test bot functionality regularly

Your bot will automatically stay updated whenever you push changes to GitHub! 🚀

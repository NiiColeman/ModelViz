# Deployment Guide for ModelViz

## Free Hosting Options

### Option 1: Vercel (Frontend) + Render (Backend) - **RECOMMENDED**

This is the best free option with generous limits and easy setup.

#### Frontend Deployment (Vercel)

1. **Sign up at [Vercel](https://vercel.com)**
   - Use your GitHub account to sign in

2. **Import your repository**
   - Click "New Project"
   - Select your ModelViz repository
   - Set root directory to: `frontend`
   - Build command: `npm run build`
   - Output directory: `build`

3. **Environment Variables** (if needed)
   - Add `REACT_APP_API_URL` with your backend URL
   - Example: `https://modelviz-api.onrender.com`

4. **Deploy**
   - Click "Deploy"
   - Your frontend will be live at: `https://your-project.vercel.app`

#### Backend Deployment (Render)

1. **Sign up at [Render](https://render.com)**
   - Use your GitHub account

2. **Create a new Web Service**
   - Click "New +" → "Web Service"
   - Connect your ModelViz repository
   - Configure:
     - Name: `modelviz-api`
     - Root Directory: `backend`
     - Environment: `Python 3`
     - Build Command: `pip install -r requirements.txt`
     - Start Command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

3. **Environment Variables**
   - Add if needed (none required for basic setup)

4. **Deploy**
   - Click "Create Web Service"
   - Your API will be live at: `https://modelviz-api.onrender.com`

5. **Important Notes**
   - Free tier spins down after 15 min of inactivity
   - First request after spin-down takes ~30 seconds
   - 750 hours/month free

---

### Option 2: Railway (Full-stack)

Railway can host both frontend and backend together.

1. **Sign up at [Railway](https://railway.app)**

2. **Deploy from GitHub**
   - Create new project from GitHub repo
   - Railway auto-detects both services

3. **Configure Services**
   - Backend: Automatically detected as Python
   - Frontend: Add build command `cd frontend && npm install && npm run build`

4. **Free Tier**
   - $5 credit/month
   - Good for small projects

---

### Option 3: Render (Full-stack)

Host both on Render.

1. **Backend**: Follow steps above

2. **Frontend as Static Site**
   - New Static Site
   - Build command: `cd frontend && npm install && npm run build`
   - Publish directory: `frontend/build`

---

## Deployment Checklist

- [ ] Update CORS settings in `backend/app/main.py`
- [ ] Add your frontend URL to allowed origins
- [ ] Update API URL in frontend code
- [ ] Test locally before deploying
- [ ] Monitor free tier limits

---

## Update CORS for Production

Edit `backend/app/main.py`:

```python
# Update CORS origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # Local development
        "https://your-frontend.vercel.app",  # Production frontend
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

## Cost Comparison

| Platform | Frontend | Backend | Free Tier Limits |
|----------|----------|---------|------------------|
| **Vercel** | ✅ Excellent | ❌ | 100GB bandwidth/month |
| **Render** | ✅ Good | ✅ Excellent | 750 hours/month, 100GB bandwidth |
| **Railway** | ✅ Good | ✅ Good | $5 credit/month (~500 hours) |
| **Netlify** | ✅ Excellent | ❌ | 100GB bandwidth/month |
| **Fly.io** | ❌ | ✅ Good | 3 small VMs free |

---

## Recommended Setup (Best Performance)

1. **Frontend**: Vercel
   - Fast CDN
   - Automatic deployments
   - Great React support

2. **Backend**: Render
   - Python/FastAPI support
   - Automatic deployments
   - Reasonable free tier

3. **Total Cost**: $0/month

---

## Alternative: All-in-One Platforms

### Heroku Alternatives (since Heroku removed free tier):

1. **Fly.io**
   - 3 shared VMs free
   - Good for full-stack apps

2. **Google Cloud Run**
   - 2 million requests/month free
   - Good for APIs

---

## Quick Deploy Commands

After setting up on platforms, deployments are automatic via git:

```bash
git add .
git commit -m "Update feature"
git push origin main
```

Both Vercel and Render will auto-deploy on push to main branch!

---

## Performance Tips for Free Tier

1. **Backend Optimization**
   - Use caching for model parsing
   - Implement request rate limiting
   - Keep backend active with a ping service (like UptimeRobot)

2. **Frontend Optimization**
   - Already optimized with React build
   - Use code splitting if needed
   - Vercel handles CDN automatically

---

## Monitoring

- **Vercel Analytics**: Built-in (free)
- **Render Logs**: Available in dashboard
- **UptimeRobot**: Keep backend alive (free pings)

---

## Need Help?

If you encounter issues:
1. Check deployment logs in platform dashboard
2. Verify environment variables
3. Test CORS configuration
4. Check free tier limits

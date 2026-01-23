# 🚀 Deploy Text Eval to Vercel

Quick guide to deploy Text Eval web application to Vercel.

## Method 1: One-Click Deploy (Fastest)

Click this button to deploy instantly:

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/Cercle-IA/lab&project-name=text-eval&repository-name=text-eval&env=PYTHON_VERSION&envDescription=Python%20version%20for%20serverless%20functions&envLink=https://vercel.com/docs/functions/runtimes/python)

This will:
1. Fork/clone the repository to your GitHub account
2. Create a new Vercel project
3. Deploy automatically
4. Provide you with a live URL

## Method 2: Import from GitHub Dashboard

1. **Go to Vercel Dashboard**
   - Visit https://vercel.com/dashboard
   - Click "Add New" → "Project"

2. **Import Repository**
   - Connect your GitHub account if not already connected
   - Select the repository: `Cercle-IA/lab`
   - Select branch: `claude/deploy-text-eval-jY4Cu`

3. **Configure**
   - Project Name: `text-eval`
   - Framework Preset: `Other`
   - Root Directory: `./`
   - Build Command: (leave empty)
   - Output Directory: `public`

4. **Deploy**
   - Click "Deploy"
   - Wait 1-2 minutes for deployment
   - Get your live URL: `https://text-eval-xxx.vercel.app`

## Method 3: Vercel CLI

```bash
# Install Vercel CLI
npm install -g vercel

# Login
vercel login

# Deploy
cd /path/to/text-eval
vercel

# For production deployment
vercel --prod
```

## What Gets Deployed

- **Frontend**: Modern web interface at `/`
  - HTML, CSS, JavaScript
  - Responsive design
  - Interactive text evaluation

- **API**: Serverless Python function at `/api/evaluate`
  - POST endpoint for text evaluation
  - Returns JSON with metrics
  - Powered by text_eval library

## After Deployment

Your Text Eval web app will be live at: `https://[your-project].vercel.app`

### Features Available:
- ✅ Text input with live evaluation
- ✅ Metric selection (readability, coherence, sentiment, bias)
- ✅ Visual results display
- ✅ Download reports as JSON
- ✅ Example texts
- ✅ Mobile-friendly interface

## Custom Domain (Optional)

To use your own domain:

1. Go to project settings in Vercel Dashboard
2. Navigate to "Domains"
3. Add your domain
4. Update DNS records as instructed

## Monitoring & Logs

View your deployment:
- Dashboard: https://vercel.com/dashboard
- Logs: Click on your project → "Functions" tab
- Analytics: Available in project settings

## Troubleshooting

**Problem**: Build fails
- **Solution**: Check that all files are committed and pushed to GitHub

**Problem**: API returns 500 error
- **Solution**: Check function logs in Vercel Dashboard → Functions

**Problem**: Page shows "404"
- **Solution**: Verify `vercel.json` configuration and redeploy

## Environment

The deployment uses:
- Python 3.9+ for serverless functions
- Static hosting for frontend
- Edge network for global CDN

## Cost

Vercel Free Tier includes:
- ✅ Unlimited deployments
- ✅ 100GB bandwidth/month
- ✅ Automatic HTTPS
- ✅ Serverless functions
- ✅ Preview deployments

## Support

- 📖 [Full Deployment Guide](README_DEPLOYMENT.md)
- 🐛 [Report Issues](https://github.com/Cercle-IA/text-eval/issues)
- 🌐 [Cercle IA](https://cercle-ia.com)

---

**Ready to deploy?** Choose one of the methods above and your Text Eval app will be live in minutes!

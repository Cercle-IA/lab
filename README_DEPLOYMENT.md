# Text Eval - Vercel Deployment Guide

This guide explains how to deploy Text Eval to Vercel.

## Prerequisites

1. A [Vercel account](https://vercel.com/signup)
2. [Vercel CLI](https://vercel.com/cli) installed (optional, for command-line deployment)

## Deployment Options

### Option 1: Deploy via Vercel Dashboard (Recommended)

1. **Push code to GitHub**
   ```bash
   git add .
   git commit -m "Add Vercel deployment configuration"
   git push origin claude/deploy-text-eval-jY4Cu
   ```

2. **Import to Vercel**
   - Go to [Vercel Dashboard](https://vercel.com/dashboard)
   - Click "Add New Project"
   - Import your GitHub repository (Cercle-IA/lab)
   - Select the branch: `claude/deploy-text-eval-jY4Cu`

3. **Configure Project**
   - Framework Preset: Other
   - Root Directory: `./` (leave as default)
   - Build Command: (leave empty)
   - Output Directory: `public`

4. **Deploy**
   - Click "Deploy"
   - Wait for deployment to complete
   - Your app will be live at `https://your-project.vercel.app`

### Option 2: Deploy via Vercel CLI

1. **Install Vercel CLI**
   ```bash
   npm install -g vercel
   ```

2. **Login to Vercel**
   ```bash
   vercel login
   ```

3. **Deploy**
   ```bash
   vercel
   ```

   Follow the prompts:
   - Set up and deploy? Yes
   - Which scope? Select your account/team
   - Link to existing project? No
   - What's your project's name? text-eval
   - In which directory is your code located? ./
   - Want to override settings? No

4. **Deploy to Production**
   ```bash
   vercel --prod
   ```

## Project Structure

```
text-eval/
├── public/              # Frontend static files
│   ├── index.html       # Main HTML file
│   ├── styles.css       # Styles
│   └── app.js           # Frontend JavaScript
├── api/                 # Serverless functions
│   └── evaluate.py      # Text evaluation endpoint
├── src/text_eval/       # Python package
│   ├── evaluator.py
│   ├── metrics.py
│   └── report.py
├── vercel.json          # Vercel configuration
├── requirements.txt     # Python dependencies
└── .vercelignore        # Files to ignore during deployment
```

## How It Works

1. **Frontend**: Static HTML/CSS/JS served from `/public`
2. **API**: Python serverless function at `/api/evaluate`
3. **Backend**: Text evaluation powered by the text_eval Python package

## Environment Variables

No environment variables are required for basic deployment.

## Custom Domain

To add a custom domain:

1. Go to your project in Vercel Dashboard
2. Navigate to Settings > Domains
3. Add your domain
4. Follow DNS configuration instructions

## Troubleshooting

### Build Fails

- Check that all dependencies are in `requirements.txt`
- Verify Python version compatibility (3.8+)
- Check build logs in Vercel Dashboard

### API Returns 500 Error

- Check function logs in Vercel Dashboard
- Verify text_eval imports are working
- Ensure dependencies are installed correctly

### Static Files Not Loading

- Verify files are in `/public` directory
- Check `vercel.json` routes configuration
- Clear browser cache

## Monitoring

View deployment logs and function invocations:
- Dashboard: https://vercel.com/dashboard
- Select your project
- Go to "Deployments" or "Functions" tab

## Limits

Vercel free tier includes:
- 100 GB bandwidth per month
- Unlimited serverless function invocations
- 10s max function duration (we configured 10s)
- 1024 MB function memory (we configured 1024 MB)

## Support

- [Vercel Documentation](https://vercel.com/docs)
- [GitHub Issues](https://github.com/Cercle-IA/text-eval/issues)
- [Cercle IA](https://cercle-ia.com)

## License

MIT License - See LICENSE file for details

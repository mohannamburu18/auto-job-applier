# 🚀 Auto Job Applier System

Automated job application system that applies to IT jobs and internships across multiple platforms including LinkedIn, Naukri, Instahyre, Wellfound, and more.

## ✨ Features

- 🎯 **Smart Filtering**: Automatically filters jobs (₹6L+ salary, ₹25K+ stipend)
- 🤖 **Multi-Platform**: LinkedIn, Naukri, Instahyre, Wellfound, Indeed, Shine, Foundit, Apna, CutShort, TopHire
- 📧 **Email Reports**: Daily summaries of applications
- 💼 **Resume Matching**: Matches jobs to your skills
- 🔄 **Auto-Apply**: Fills forms automatically
- 📊 **Analytics**: Track success rates and responses

## 🔧 Installation

### Prerequisites
- Python 3.8+
- Google Chrome browser
- Gmail account
- Git

### Setup Steps

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/auto-job-applier.git
cd auto-job-applier
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure environment**
```bash
cp .env.example .env
# Edit .env with your credentials
```

4. **Add your resume**
```bash
# Place your resume PDF in resume/ folder
mkdir resume
cp /path/to/your/resume.pdf resume/
```

5. **Run the application**
```bash
python main.py
```

## ⚙️ Configuration

Edit `.env` file with your credentials:

```env
LINKEDIN_EMAIL=your_email@gmail.com
LINKEDIN_PASSWORD=your_password
NAUKRI_EMAIL=your_email@gmail.com
NAUKRI_PASSWORD=your_password
SENDER_EMAIL=your_email@gmail.com
SENDER_PASSWORD=your_gmail_app_password
GEMINI_API_KEY=your_api_key
MIN_SALARY=600000
MIN_STIPEND=25000
```

## 🚀 Running Options

### Option 1: Run Once
```bash
python main.py
```

### Option 2: Schedule Daily (Linux/Mac)
```bash
crontab -e
# Add: 0 9 * * * cd /path/to/auto-job-applier && python3 main.py
```

### Option 3: GitHub Actions (Cloud)
1. Fork this repository
2. Add secrets in Settings → Secrets
3. Enable GitHub Actions
4. Runs automatically daily at 9 AM IST

## 📁 Project Structure

```
auto-job-applier/
├── main.py                 # Main application
├── requirements.txt        # Dependencies
├── .env                    # Configuration (create this)
├── scrapers/              # Job scrapers for each platform
├── appliers/              # Auto-apply scripts
├── utils/                 # Utilities (email, filters, AI)
├── data/                  # Applied jobs data
└── resume/                # Your resume
```

## 🐛 Troubleshooting

**Issue: Login fails**
- Check credentials in `.env`
- Disable 2FA temporarily
- Check for CAPTCHA

**Issue: ChromeDriver error**
```bash
pip install --upgrade selenium webdriver-manager
```

**Issue: Email not sending**
- Use Gmail App Password (not regular password)
- Enable 2-Step Verification
- Generate app password from Google Account

## 📈 Expected Results

- 20-30 applications sent daily
- 5-10% callback rate
- 3-5 hours saved per day
- Email reports with all applications

## 🔐 Security

- Never commit `.env` file
- Use app passwords for Gmail
- Store secrets in GitHub Secrets for Actions
- Enable 2FA on job platforms

## 📞 Support

For issues:
- Open a GitHub issue
- Email: mohannamburu1343@gmail.com

## 📄 License

MIT License - feel free to use and modify

## 🎉 Quick Start

```bash
git clone https://github.com/yourusername/auto-job-applier.git
cd auto-job-applier
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your details
python main.py
```

Happy Job Hunting! 🚀
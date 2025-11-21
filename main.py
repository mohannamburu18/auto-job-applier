"""
Auto Job Applier - Main Entry Point
Coordinates all scrapers and appliers across multiple platforms
"""
import os
import time
from datetime import datetime
from dotenv import load_dotenv
from scrapers.linkedin_scraper import LinkedInScraper
from scrapers.naukri_scraper import NaukriScraper
from scrapers.instahyre_scraper import InstahyreScraper
from scrapers.wellfound_scraper import WellfoundScraper
from scrapers.indeed_scraper import IndeedScraper
from scrapers.shine_scraper import ShineScraper
from scrapers.foundit_scraper import FounditScraper
from scrapers.apna_scraper import ApnaScraper
from scrapers.cutshort_scraper import CutShortScraper
from scrapers.tophire_scraper import TopHireScraper
from utils.email_sender import EmailSender
from utils.filter import JobFilter
from utils.resume_parser import ResumeParser
import pandas as pd

# Load environment variables
load_dotenv()

class AutoJobApplier:
    def __init__(self):
        self.min_salary = int(os.getenv('MIN_SALARY', 600000))
        self.min_stipend = int(os.getenv('MIN_STIPEND', 25000))
        self.email_sender = EmailSender()
        self.job_filter = JobFilter(self.min_salary, self.min_stipend)
        self.resume_parser = ResumeParser()
        self.applied_jobs = []
        self.hr_contacted = []
        
    def run(self):
        """Main execution flow"""
        print("🚀 Starting Auto Job Applier System...")
        print(f"📅 Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("-" * 60)
        
        # Initialize all scrapers
        scrapers = {
            'LinkedIn': LinkedInScraper(),
            'Naukri': NaukriScraper(),
            'Instahyre': InstahyreScraper(),
            'Wellfound': WellfoundScraper(),
            'Indeed': IndeedScraper(),
            'Shine': ShineScraper(),
            'Foundit': FounditScraper(),
            'Apna': ApnaScraper(),
            'CutShort': CutShortScraper(),
            'TopHire': TopHireScraper()
        }
        
        all_jobs = []
        
        # Scrape jobs from all platforms
        for platform, scraper in scrapers.items():
            try:
                print(f"\n🔍 Scraping {platform}...")
                jobs = scraper.scrape_jobs()
                filtered_jobs = self.job_filter.filter_jobs(jobs)
                print(f"✅ Found {len(filtered_jobs)} matching jobs on {platform}")
                all_jobs.extend(filtered_jobs)
                time.sleep(5)  # Rate limiting
            except Exception as e:
                print(f"❌ Error scraping {platform}: {str(e)}")
                continue
        
        print(f"\n📊 Total jobs found: {len(all_jobs)}")
        
        # Apply to jobs
        print("\n💼 Starting application process...")
        for job in all_jobs[:50]:  # Limit to 50 applications per day
            try:
                result = self.apply_to_job(job)
                if result['success']:
                    self.applied_jobs.append(result)
                    print(f"✅ Applied: {job['title']} at {job['company']}")
                time.sleep(10)  # Delay between applications
            except Exception as e:
                print(f"❌ Failed to apply: {str(e)}")
                continue
        
        # Save results
        self.save_results()
        
        # Send email report
        self.send_report()
        
        print("\n🎉 Job application process completed!")
        print(f"📧 Email report sent to {os.getenv('RECEIVER_EMAIL')}")
        
    def apply_to_job(self, job):
        """Apply to a single job"""
        platform = job['platform']
        
        # Import appropriate applier
        if platform == 'LinkedIn':
            from appliers.linkedin_applier import LinkedInApplier
            applier = LinkedInApplier()
        elif platform == 'Naukri':
            from appliers.naukri_applier import NaukriApplier
            applier = NaukriApplier()
        elif platform == 'Instahyre':
            from appliers.instahyre_applier import InstahyreApplier
            applier = InstahyreApplier()
        else:
            # Generic applier for other platforms
            from appliers.generic_applier import GenericApplier
            applier = GenericApplier()
        
        return applier.apply(job)
    
    def save_results(self):
        """Save applied jobs to CSV"""
        os.makedirs('data', exist_ok=True)
        df = pd.DataFrame(self.applied_jobs)
        df.to_csv('data/applied_jobs.csv', mode='a', header=not os.path.exists('data/applied_jobs.csv'), index=False)
        
    def send_report(self):
        """Send daily email report"""
        report = self.generate_report()
        self.email_sender.send_daily_report(report, self.applied_jobs)
        
    def generate_report(self):
        """Generate daily report summary"""
        return {
            'date': datetime.now().strftime('%Y-%m-%d'),
            'total_applications': len(self.applied_jobs),
            'platforms': self._count_by_platform(),
            'top_matches': self.applied_jobs[:5]
        }
    
    def _count_by_platform(self):
        """Count applications by platform"""
        counts = {}
        for job in self.applied_jobs:
            platform = job.get('platform', 'Unknown')
            counts[platform] = counts.get(platform, 0) + 1
        return counts

if __name__ == "__main__":
    app = AutoJobApplier()
    app.run()

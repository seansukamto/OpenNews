"""
YouTube Channels Configuration

Add YouTube channel IDs here to scrape videos from those channels.
The system will fetch recent videos and their transcripts.

How to find a YouTube Channel ID:
1. Go to the YouTube channel page
2. View page source (Ctrl+U or Cmd+U)
3. Search for "channelId" - you'll find something like: "channelId":"UCxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
4. Copy the channel ID: UCxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

Example channel IDs (commented out - uncomment to use):
"""
YOUTUBE_CHANNELS = [
     # Add your own channel IDs here:
     # "UCxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
     # "UCevUmOfLTUX9MNGJQKsPdIA",  # Example: Data Structures & Algorithms educational channel
     # "UCawZsQWqfGSbCI5yjkdVkTA",  # Example: Tech tutorial channel
   
]


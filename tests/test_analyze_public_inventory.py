import unittest
from tools.youtube_audit.analyze_public_inventory import analyze

class PublicInventoryAnalysisTests(unittest.TestCase):
    def test_counts_missing_fields_and_deduplicates(self):
        payload={"videos":[
          {"video_id":"abc","title":"A #Shorts","upload_date":"","timestamp":None,"duration_seconds":30,"view_count":10,"like_count":None,"comment_count":None},
          {"video_id":"def","title":"B #shorts","upload_date":"","timestamp":None,"duration_seconds":120,"view_count":20,"like_count":None,"comment_count":None},
          {"video_id":"abc","title":"duplicate","upload_date":"","timestamp":None,"duration_seconds":None,"view_count":0,"like_count":None,"comment_count":None}],
          "complete":True,"expected_playlist_count":3}
        result=analyze(payload)
        self.assertEqual(result["row_count"],3)
        self.assertEqual(result["unique_video_ids"],2)
        self.assertEqual(result["duplicate_ids"],1)
        self.assertEqual(result["upload_dates_present"],0)
        self.assertEqual(result["duration_missing"],1)
        self.assertEqual(result["duration_bands"]["<=60 sec"]["videos"],1)
        self.assertEqual(result["top_title_hashtags"][0],("shorts",2))
if __name__=="__main__": unittest.main()

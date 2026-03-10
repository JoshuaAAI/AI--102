// Azure Video Indexer - Upload and Index Video Sample
// Required NuGet packages: System.Net.Http (included in .NET)
// Replace the following placeholders:
// - <your-account-id>: Your Video Indexer account ID from Azure portal
// - <your-dev-portal-key>: Your API key from the Video Indexer developer portal
// - <https-or-sas-url-to-media>: Public HTTPS URL or SAS URL to your video file

using System;
using System.Net.Http;
using System.Net.Http.Headers;
using System.Threading.Tasks;
using System.Web;

class AviUploadSample
{
    static async Task Main()
    {
        var region    = "trial";            // e.g., "westus2" or "trial"
        var accountId = "<your-account-id>";
        var apiKey    = "<your-dev-portal-key>";
        var videoUrl  = "<https-or-sas-url-to-media>";
        var name      = "Contoso Product Demo";
        var callback  = "https://example.com/avi-callback"; // optional

        // 1) Get account access token (classic flow)
        var http = new HttpClient();
        http.DefaultRequestHeaders.Add("Ocp-Apim-Subscription-Key", apiKey);

        var tokenResp = await http.GetStringAsync(
            $"https://api.videoindexer.ai/Auth/{region}/Accounts/{accountId}/AccessToken?allowEdit=true");

        var token = tokenResp.Trim('"'); // endpoint returns a JSON string literal

        // 2) Upload: POST .../Videos with bearer token
        var qs = $"name={Uri.EscapeDataString(name)}" +
                 $"&videoUrl={HttpUtility.UrlEncode(videoUrl)}" +
                 "&privacy=Private&indexingPreset=Default&streamingPreset=None" +
                 $"&callbackUrl={HttpUtility.UrlEncode(callback)}";

        var uploadUri = $"https://api.videoindexer.ai/{region}/Accounts/{accountId}/Videos?{qs}";

        var req = new HttpRequestMessage(HttpMethod.Post, uploadUri);
        req.Headers.Authorization = new AuthenticationHeaderValue("Bearer", token);

        var upload = await http.SendAsync(req);
        upload.EnsureSuccessStatusCode();

        var json = await upload.Content.ReadAsStringAsync();   // contains videoId and initial state

        Console.WriteLine(json);
    }
}

// Note: This example demonstrates uploading and indexing a video using Azure Video Indexer API.
// The process involves two steps:
// 1. Obtain an access token using your API key
// 2. Upload the video using the access token for authentication
// The response includes a videoId which can be used to check indexing progress and retrieve insights.
// Indexing presets: Default (full indexing), AudioOnly, VideoOnly, BasicAudio, etc.
// Once indexing completes, you can retrieve video insights (faces, keywords, emotions, OCR, etc.) using the videoId.

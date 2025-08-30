from flask import Flask, request, jsonify
import cloudscraper

app = Flask(__name__)

@app.route('/fetch-chapter', methods=['POST'])
def fetch_chapter():
    data = request.json
    url = data.get('url')
    chapter_number = data.get('number')

    if not url:
        return jsonify({'error': 'Missing URL'}), 400

    try:
        scraper = cloudscraper.create_scraper()
        response = scraper.get(url)

        if response.status_code != 200:
            return jsonify({'error': 'Failed to fetch URL', 'status': response.status_code}), 500

        html = response.text
        title = html.split('<h1>')[1].split('</h1>')[0].strip()
        content_html = html.split('<div id="htmlContent">')[1].split('</div>')[0].strip()
        content_text = content_html.replace('<br />', '\n').replace('&nbsp;', ' ')

        return jsonify({
            'title': title,
            'content': content_text,
            'url': url,
            'number': chapter_number
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
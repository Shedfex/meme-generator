import os, io, base64, textwrap
from flask import Flask, render_template, request
from PIL import Image, ImageDraw, ImageFont, ImageOps, UnidentifiedImageError

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024
Image.MAX_IMAGE_PIXELS = 25_000_000

def make_meme(file, top, bottom):
    with Image.open(file) as source:
        image = ImageOps.exif_transpose(source).convert('RGB')
    image.thumbnail((1600, 1600))
    if min(image.size) < 80:
        raise ValueError('Slika je premajhna.')
    draw = ImageDraw.Draw(image)
    w, h = image.size
    for text, upper in [(top, True), (bottom, False)]:
        if not text.strip():
            continue
        for size in range(max(10, min(w // 9, h // 5)), 5, -1):
            font = ImageFont.truetype('DejaVuSans-Bold.ttf', size)
            stroke = max(1, size // 14)
            lines = textwrap.wrap(text.upper(), width=max(1, int(w / (size * .65))))
            label = '\n'.join(lines)
            box = draw.multiline_textbbox((0, 0), label, font=font, stroke_width=stroke, spacing=2, align='center')
            if box[2]-box[0] <= w*.94 and box[3]-box[1] <= h*.43:
                break
        else:
            raise ValueError('Besedilo je predolgo za to sliko.')
        x = (w - (box[2]-box[0]))/2 - box[0]
        y = (h*.03 if upper else h*.97-(box[3]-box[1])) - box[1]
        draw.multiline_text((x,y), label, font=font, fill='white', stroke_width=stroke, stroke_fill='black', align='center', spacing=2)
    out = io.BytesIO()
    image.save(out, 'PNG')
    return base64.b64encode(out.getvalue()).decode('ascii')

@app.route('/', methods=['GET', 'POST'])
def index():
    result = error = None
    top = bottom = ''
    if request.method == 'POST':
        top, bottom = request.form.get('top','')[:160], request.form.get('bottom','')[:160]
        try:
            file = request.files.get('image')
            if not file or not file.filename:
                raise ValueError('Izberi sliko.')
            result = make_meme(file, top, bottom)
        except (ValueError, OSError, UnidentifiedImageError, Image.DecompressionBombError):
            error = 'Slike ni mogoče obdelati. Izberi veljavno sliko in krajše besedilo.'
    return render_template('index.html', result=result, error=error, top=top, bottom=bottom, docker=os.getenv('APP_ENV') == 'docker')

@app.errorhandler(413)
def too_large(error):
    return 'Datoteka je prevelika (omejitev 10 MB).', 413

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.getenv('PORT','5000')))

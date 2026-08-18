import re

filepath = r"c:\Users\najar\Desktop\Social\Kon-Iqs\index.html"

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Find the testimonials section
start_marker = '<!-- ═══════════════════════════════════════════ TESTIMONIALS ═══════════════════════════════════════════ -->'
end_marker_tag = '</section>'

start_idx = content.find(start_marker)
end_idx = content.find(end_marker_tag, start_idx) + len(end_marker_tag)

old_section = content[start_idx:end_idx]

# Extract h2
h2_match = re.search(r'<h2 class="reveal-up">(.+?)</h2>', old_section)
h2_text = h2_match.group(1)

# Extract the 3 existing cards (blockquote + figcaption inner)
cards = re.findall(
    r'<figure class="testimonial-card">\s*'
    r'(.*?)'
    r'\s*</figure>',
    old_section,
    re.DOTALL
)

print(f"Found {len(cards)} existing cards")

# Build new section with 2 slides of 3 cards each
new_section = f'''<!-- ═══════════════════════════════════════════ TESTIMONIALS ═══════════════════════════════════════════ -->
<section class="testimonials-section">
  <h2 class="reveal-up">{h2_text}</h2>
  <div class="testimonials-slider reveal-up">
    <button class="slider-arrow slider-prev" id="testimPrev" aria-label="Previous">
      <span class="material-symbols-outlined">chevron_left</span>
    </button>
    <div class="slider-viewport">
      <div class="slider-track" id="testimonialTrack">
        <!-- Slide 1 -->
        <div class="slider-slide">
          <figure class="testimonial-card">
            {cards[0]}
          </figure>
          <figure class="testimonial-card">
            {cards[1]}
          </figure>
          <figure class="testimonial-card">
            {cards[2]}
          </figure>
        </div>
        <!-- Slide 2 -->
        <div class="slider-slide">
          <figure class="testimonial-card">
            <blockquote>\u00ab\u0546\u0578\u0580 \u057f\u0576\u0565\u0580\u056b \u0570\u056b\u0574\u0576\u0561\u0564\u0580\u0578\u0582\u0574\u0568 \u057d\u056f\u057d\u0565\u056c\u056b\u0576\u0584 \u0566\u0580\u0578\u0575\u056b\u0576\u0589 \u0539\u056b\u0574\u0568 \u0561\u0576\u0574\u056b\u057b\u0561\u057a\u0565\u057d \u0574\u0561\u057d\u0576\u0561\u056f\u0569\u0561\u056e \u0567\u0580\u0589\u00bb</blockquote>
            <figcaption>
              <div class="testimonial-avatar-placeholder"></div>
              <div>
                <div class="testimonial-name">\u0540\u0561\u0573\u0561\u056d\u0578\u0580\u0564</div>
                <div class="testimonial-role">\u054b\u0580\u0561\u0575\u056b\u0576 \u057e\u056b\u056c\u056c\u0561 \u00b7 \u054d\u0565\u0582\u0561\u0576</div>
              </div>
            </figcaption>
          </figure>
          <figure class="testimonial-card">
            <blockquote>\u00ab\u0531\u0574\u0567\u0576 \u0585\u0580\u0568 \u057f\u0565\u057d\u0576\u0578\u0582\u0574 \u0567\u056b\u0576\u0584, \u0569\u0565 \u056b\u0576\u0579 \u0567 \u056f\u0561\u057f\u0561\u0580\u057e\u0578\u0582\u0574\u0589 \u0533\u0576\u0561\u0570\u0561\u057f\u0574\u0561\u0576 \u0570\u0561\u0580\u0581\u0578\u0582\u0574 \u0569\u0561\u0583\u0561\u0576\u0581\u056b\u056f\u0578\u0582\u0569\u0575\u0578\u0582\u0576 \u0579\u056f\u0561\u0580\u0589\u00bb</blockquote>
            <figcaption>
              <div class="testimonial-avatar-placeholder"></div>
              <div>
                <div class="testimonial-name">\u0540\u0561\u0573\u0561\u056d\u0578\u0580\u0564</div>
                <div class="testimonial-role">\u054c\u0565\u057d\u057f\u0578\u0580\u0561\u0576 \u00b7 \u0535\u0580\u0587\u0561\u0576</div>
              </div>
            </figcaption>
          </figure>
          <figure class="testimonial-card">
            <blockquote>\u00ab\u0546\u0561\u056d\u0561\u0570\u0561\u0577\u056b\u057e\u0568 \u0579\u0563\u0565\u0580\u0561\u0566\u0561\u0576\u0581\u0565\u0581\u056b\u0576, \u0587 \u0561\u0574\u0567\u0576 \u056b\u0576\u0579 \u0577\u056b\u0576\u0565\u0581\u056b\u0576\u055d \u0570\u0561\u0574\u0561\u057a\u0561\u057f\u0561\u057d\u056d\u0561\u0576 \u0567\u0580 \u0570\u0561\u0574\u0561\u0571\u0561\u0575\u0576\u0565\u0581\u057e\u0561\u056e\u056b\u0576\u0589\u00bb</blockquote>
            <figcaption>
              <div class="testimonial-avatar-placeholder"></div>
              <div>
                <div class="testimonial-name">\u0540\u0561\u0573\u0561\u056d\u0578\u0580\u0564</div>
                <div class="testimonial-role">\u0532\u0576\u0561\u056f\u0565\u056c\u056b \u0577\u0565\u0576\u0584 \u00b7 \u0535\u0572\u0565\u0563\u0576\u0561\u0571\u0578\u0580</div>
              </div>
            </figcaption>
          </figure>
        </div>
      </div>
    </div>
    <button class="slider-arrow slider-next" id="testimNext" aria-label="Next">
      <span class="material-symbols-outlined">chevron_right</span>
    </button>
  </div>
  <div class="slider-pagination" id="testimonialDots">
    <button class="slider-dot active" data-index="0"></button>
    <button class="slider-dot" data-index="1"></button>
  </div>
</section>'''

content = content[:start_idx] + new_section + content[end_idx:]

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("SUCCESS: 6-review slider with 2 slides created")

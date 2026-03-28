import bs4
import re

with open('portfolio/templates/index.html', 'r', encoding='utf-8') as f:
    soup = bs4.BeautifulSoup(f, 'html.parser')

# Create the new container
portfolio_container = soup.new_tag('div', attrs={'class': 'portfolio-container container'})

sidebar = soup.new_tag('aside', attrs={'class': 'sidebar'})
main_content = soup.new_tag('main', attrs={'class': 'main-content'})

portfolio_container.append(sidebar)
portfolio_container.append(main_content)

# Extract sections
hero = soup.find(id='hero')
about = soup.find(id='about')
contact_strip = soup.find(id='contact')
experience = soup.find(id='experience')
additional = soup.find(id='additional-experience')
projects = soup.find(id='projects')
skills = soup.find(id='skills')
education = soup.find(id='education')

# We'll use a helper to wrap content into sidebar/main blocks
def create_block(old_section, block_class, title_class, new_title_text=None, content_wrapper=None):
    if not old_section: return None
    block = soup.new_tag('div', attrs={'id': old_section.get('id', ''), 'class': f"{block_class} fade-in"})
    
    # Extract original title
    title_tag = old_section.find(class_='section-title')
    title_text = new_title_text if new_title_text else (title_tag.text if title_tag else "")
    
    if title_text:
        new_title = soup.new_tag('h2', attrs={'class': title_class})
        new_title.string = title_text
        block.append(new_title)
        
    return block

# --- SIDEBAR (Left) ---

# 1. Contact
# Extract the chips from the contact_strip
contact_block = soup.new_tag('div', attrs={'id': 'contact', 'class': 'sidebar-block fade-in'})
contact_title = soup.new_tag('h2', attrs={'class': 'sidebar-title'})
contact_title.string = "Contact"
contact_block.append(contact_title)

contact_vert = soup.new_tag('div', attrs={'class': 'contact-vertical'})
if contact_strip:
    for chip in contact_strip.find_all('a'):
        contact_vert.append(chip)
contact_block.append(contact_vert)
sidebar.append(contact_block)

# 2. Skills
skills_block = create_block(skills, 'sidebar-block', 'sidebar-title')
skills_vert = soup.new_tag('div', attrs={'class': 'skills-vertical'})
if skills:
    skills_grid = skills.find(class_='skills-grid')
    if skills_grid:
        for group in skills_grid.find_all(class_='skill-group', recursive=False):
            skills_vert.append(group)
skills_block.append(skills_vert)
sidebar.append(skills_block)

# 3. Education
edu_block = create_block(education, 'sidebar-block', 'sidebar-title', new_title_text="Education & Certs")
edu_vert = soup.new_tag('div', attrs={'class': 'edu-vertical'})
if education:
    edu_grid = education.find(class_='edu-grid')
    if edu_grid:
        for card in edu_grid.find_all(class_='edu-card', recursive=False):
            edu_vert.append(card)
edu_block.append(edu_vert)
sidebar.append(edu_block)


# --- MAIN CONTENT (Right) ---

# 1. About
about_block = create_block(about, 'main-block', 'main-title')
if about:
    about_content = about.find(class_='about-content')
    if about_content:
        about_block.append(about_content)
main_content.append(about_block)

# 2. Work Experience
exp_block = create_block(experience, 'main-block', 'main-title')
if experience:
    timeline = experience.find(class_='timeline')
    if timeline:
        exp_block.append(timeline)
main_content.append(exp_block)

# 3. Additional Experience
add_block = create_block(additional, 'main-block', 'main-title')
if additional:
    compact_grid = additional.find(class_='compact-grid')
    if compact_grid:
        add_block.append(compact_grid)
main_content.append(add_block)

# 4. Projects
proj_block = create_block(projects, 'main-block', 'main-title')
if projects:
    proj_grid = projects.find(class_='projects-grid')
    if proj_grid:
        proj_block.append(proj_grid)
main_content.append(proj_block)

# Now remove the old sections from body
for sec in [about, experience, additional, projects, skills, education]:
    if sec:
        sec.decompose()

# Insert the portfolio_container right after the hero section
hero.insert_after(portfolio_container)

with open('portfolio/templates/index.html', 'w', encoding='utf-8') as f:
    f.write(str(soup))

print("DOM restructuring complete.")

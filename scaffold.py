import os
import json

base_dir = "/Users/arminzimic/.gemini/antigravity/scratch/izi-initiative"

# --- Define content for pages based on latest user input ---

pages = {
    "about": {
        "title": "Who We Are - iZi Initiative",
        "h1": "Who We Are",
        "content": """
        <section class="section-padding bg-deep-black text-white">
          <div class="container-large">
            <h2 class="section-badge">About iZi</h2>
            <p style="font-size: 1.25rem; max-width: 900px; margin-bottom: 2rem; line-height: 1.8;">Igrajmo Zajedno Inicijativa (IZI) is a civil society organisation from Bosnia and Herzegovina dedicated to using sport as a tool for meaningful social transformation. We officially became an organisation in 2020, but our work began much earlier, in 2015, within a regional effort that used sport to counter discrimination and bring young people together across borders in the Western Balkans.</p>
            <p style="font-size: 1.25rem; max-width: 900px; margin-bottom: 2rem; line-height: 1.8;">Those early years shaped our character and approach. They taught us that real change happens slowly, through consistent presence, respectful cooperation, and shared experiences that allow people to reconnect beyond stereotypes and divisions. Our identity is grounded in the belief that every young person deserves access to safe, inclusive, and supportive spaces for play, learning, and development.</p>
            <p style="font-size: 1.25rem; max-width: 900px; margin-bottom: 2rem; line-height: 1.8;">Bosnia and Herzegovina remains a place where communities live side by side but rarely interact. Many children grow up without meeting peers from another ethnic, cultural, or social background. In this context, sport becomes a bridge. It offers a neutral space where children can see one another as teammates, not categories, and where competition is replaced with fair play, curiosity, and connection.</p>
            <p style="font-size: 1.25rem; max-width: 900px; margin-bottom: 2rem; line-height: 1.8;">IZI works across the entire country including the Federation of Bosnia and Herzegovina, Republika Srpska, and the Brčko District with a special focus on rural, remote, and socially divided areas where opportunities for contact are limited. IZI also actively works in Montenegro and has successfully transferred our methods to partner civil society organizations in the region through ERASMUS programs and other related activities.</p>
            <p style="font-size: 1.25rem; max-width: 900px; margin-bottom: 4rem; line-height: 1.8;">Over time, IZI has become recognised as a trusted local actor capable of working sensitively and effectively in post-conflict environments. Our partnership with the Vienna-based respected CSO VIDC (fairplay initiative) strengthened this path. Together, we co-developed the Football Zajedno project which was later recognised by UEFA as a good practice example for Football and Social Responsibility. From that point forward, our work gained structure, methodology, and visibility. More importantly, it gained momentum.</p>
            
            <hr style="border:0;height:1px;background:#333;margin:4rem 0;">
            
            <h2 class="section-badge" id="team">Meet Our Team</h2>
            <p style="font-size: 1.25rem; max-width: 900px; margin-bottom: 4rem; line-height: 1.8;">At Igrajmo Zajedno Inicijativa (IZI), our team is a big part of why people enjoy working with us. We are known for being open, welcoming and easy to approach, while also being reliable and committed. We believe that inclusion, trust and equality are not only goals of our work, but values that shape how we work with each other and with communities. Our team brings together experience, creativity and care, creating an atmosphere where people feel comfortable, motivated and taken seriously.</p>

            <div class="team-grid" style="display: grid; grid-template-columns: 1fr; gap: 4rem;">
                <!-- BENJO -->
                <div style="display: flex; gap: 3rem; flex-wrap: wrap;">
                    <div style="flex: 1; min-width: 300px;">
                        <img src="https://images.unsplash.com/photo-1500648767791-00dcc994a43e?q=80&w=600&auto=format&fit=crop" alt="Portrait of Benjamin Dragolj" style="width: 100%; border-radius: 8px;">
                    </div>
                    <div style="flex: 2; min-width: 300px;">
                        <h3 style="font-size: 2rem; margin-bottom: 0.5rem;">Benjamin Dragolj</h3>
                        <p style="color: var(--izi-red); font-weight: bold; text-transform: uppercase; margin-bottom: 1.5rem;">Founder and Project Manager</p>
                        <p style="font-size: 1.1rem; line-height: 1.7;">Benjo has spent most of his life around football and football-based community work, and it shows in how naturally he connects sport with people. He understands the game from the inside, but his real strength lies in using sport as a space for learning, cooperation and social change. For many years, he has worked on sports education and inclusion-focused initiatives across Bosnia and Herzegovina and the Western Balkans. After years of working in inclusive sport and community projects, Benjo founded Igrajmo Zajedno Inicijativa (IZI) together with collaborators who shared the same belief in sport as a tool for social transformation. The organisation grew directly out of practical field experience. Benjamin is known for his calm approach and his ability to find solutions even when things get complicated. He has a clear vision of sport as a tool for social transformation and a strong sense of responsibility toward communities and partners. At IZI, he looks after the overall direction of projects, works closely with partners and donors, and makes sure that ideas are turned into meaningful activities on the ground.</p>
                    </div>
                </div>

                <!-- MIRNA -->
                <div style="display: flex; gap: 3rem; flex-wrap: wrap; flex-direction: row-reverse;">
                    <div style="flex: 1; min-width: 300px;">
                        <img src="https://images.unsplash.com/photo-1494790108377-be9c29b29330?q=80&w=600&auto=format&fit=crop" alt="Portrait of Mirna Hrapović" style="width: 100%; border-radius: 8px;">
                    </div>
                    <div style="flex: 2; min-width: 300px;">
                        <h3 style="font-size: 2rem; margin-bottom: 0.5rem;">Mirna Hrapović</h3>
                        <p style="color: var(--izi-red); font-weight: bold; text-transform: uppercase; margin-bottom: 1.5rem;">Project Coordinator and Communications Lead</p>
                        <p style="font-size: 1.1rem; line-height: 1.7;">Mirna is the person who connects ideas, people and systems at Igrajmo Zajedno Inicijativa (IZI). She coordinates projects, works closely with partners and teams, and helps turn ideas into activities that make sense on the ground. At the same time, she shapes how IZI communicates with the public, giving the organisation its voice, visibility and character. With a background in political science and Southeast European Studies, Mirna always looks at projects in a wider context, connecting local activities with regional realities and social change. Her experience in marketing, communications and the creative sector adds a strong sense of storytelling and clarity to IZI's work, helping complex ideas reach people in an accessible way. Mirna is also a DJ, which fits her role more than it might seem. She has a strong sense of rhythm, atmosphere and people, and knows how to keep energy high while staying focused on responsibility and quality. She moves comfortably between structure and creativity, seriousness and humour, and that balance is a big part of what makes IZI work the way it does. Curious, creative and committed, she brings both critical thinking and fun into everything she does.</p>
                    </div>
                </div>

                <!-- SELMA -->
                <div style="display: flex; gap: 3rem; flex-wrap: wrap;">
                    <div style="flex: 1; min-width: 300px;">
                        <img src="https://images.unsplash.com/photo-1534528741775-53994a69daeb?q=80&w=600&auto=format&fit=crop" alt="Portrait of Selma Memović" style="width: 100%; border-radius: 8px;">
                    </div>
                    <div style="flex: 2; min-width: 300px;">
                        <h3 style="font-size: 2rem; margin-bottom: 0.5rem;">Selma Memović</h3>
                        <p style="color: var(--izi-red); font-weight: bold; text-transform: uppercase; margin-bottom: 1.5rem;">Project Assistant and Coach</p>
                        <p style="font-size: 1.1rem; line-height: 1.7;">Selma brings a mix of experience, ambition and warmth into everything she does at Igrajmo Zajedno Inicijativa (IZI). As a former football player and an active coach, she understands sport from the inside and knows what it means to grow up in environments where opportunities for girls are often limited. This lived experience strongly shapes the way she works with children and youth today. At IZI, Selma supports the planning and delivery of activities and works closely with children, young people, volunteers, clubs and schools. She is often the person making sure that everyone feels welcome, informed and comfortable, paying attention to details that help create a positive and inclusive atmosphere. On the field and in workshops, she combines clarity and structure with encouragement and care. Deeply involved in women's football, Selma is a visible role model for girls. She believes in leading by example and in creating spaces where girls feel confident to participate, express themselves and take ownership of their place in sport. Her approach is grounded, supportive and empowering, which is why children and youth connect with her easily and trust her quickly. Beyond daily project work, Selma is the mind behind FutureFEM, the first conference dedicated to the future of women's football in Bosnia and Herzegovina. Through this initiative and her broader engagement, she actively contributes to opening conversations, building networks and strengthening the position of women and girls in sport.</p>
                    </div>
                </div>
            </div>

            <hr style="border:0;height:1px;background:#333;margin:4rem 0;">

            <div style="background: var(--dark-gray); padding: 3rem; border-radius: 8px;">
                <h3 style="font-size: 1.5rem; margin-bottom: 1rem;">Our wider team</h3>
                <p style="font-size: 1.1rem; line-height: 1.7;">Beyond the core team, IZI works with a broad regional network of facilitators, coaches and volunteers, many of whom have been part of our programmes for years. This network grew organically through long-term cooperation and shared values, and it allows IZI to work across different communities while staying locally rooted. Together, we create spaces where inclusion is practiced, not just discussed.</p>
            </div>

          </div>
        </section>
        """
    },
    "work": {
        "title": "What We Do - iZi Initiative",
        "h1": "What We Do",
        "content": """
        <section class="section-padding bg-deep-black text-white">
          <div class="container-large">
            <h2 class="section-badge">Our Focus Areas</h2>
            <p style="font-size: 1.25rem; max-width: 900px; margin-bottom: 4rem; line-height: 1.8;">We focus on designing high-quality and meaningful sport-based activities that create opportunities for connection, learning, confidence-building, and leadership.</p>

            <div class="cards-grid-3" style="gap: 2rem; margin-bottom: 6rem;">
                
                <!-- Focus Area 1 -->
                <div class="action-card bg-dark-gray" style="border: 1px solid var(--dark-gray); background: var(--dark-gray); display: flex; flex-direction: column;">
                  <i data-lucide="users" style="width:32px;height:32px;color:var(--izi-red);margin-bottom:1.5rem;"></i>
                  <h3 style="font-size: 1.5rem; margin-bottom: 1rem;">Inclusive Sport</h3>
                  <p style="font-size: 1rem; opacity: 0.8; margin-bottom: 2rem;">We use sport as a tool to build empathy, understanding, and cooperation.</p>
                  <a href="#" class="card-link" data-modal-target="#modal-inclusive" style="color:var(--izi-red); font-weight:bold; text-transform:uppercase; font-size:0.9rem; margin-top:auto;">Read More <i data-lucide="arrow-right" style="width:16px;height:16px;vertical-align:-2px;margin-left:4px;"></i></a>
                </div>

                <!-- Focus Area 2 -->
                <div class="action-card bg-dark-gray" style="border: 1px solid var(--dark-gray); background: var(--dark-gray); display: flex; flex-direction: column;">
                  <i data-lucide="globe" style="width:32px;height:32px;color:var(--izi-red);margin-bottom:1.5rem;"></i>
                  <h3 style="font-size: 1.5rem; margin-bottom: 1rem;">Cross-Community Engagement</h3>
                  <p style="font-size: 1rem; opacity: 0.8; margin-bottom: 2rem;">We create opportunities for youth to interact and build trust, challenging segregation.</p>
                  <a href="#" class="card-link" data-modal-target="#modal-community" style="color:var(--izi-red); font-weight:bold; text-transform:uppercase; font-size:0.9rem; margin-top:auto;">Read More <i data-lucide="arrow-right" style="width:16px;height:16px;vertical-align:-2px;margin-left:4px;"></i></a>
                </div>

                <!-- Focus Area 3 -->
                <div class="action-card bg-dark-gray" style="border: 1px solid var(--dark-gray); background: var(--dark-gray); display: flex; flex-direction: column;">
                  <i data-lucide="shield" style="width:32px;height:32px;color:var(--izi-red);margin-bottom:1.5rem;"></i>
                  <h3 style="font-size: 1.5rem; margin-bottom: 1rem;">Gender Equality</h3>
                  <p style="font-size: 1rem; opacity: 0.8; margin-bottom: 2rem;">We work to remove barriers that limit girls' and young women’s participation in sport.</p>
                  <a href="#" class="card-link" data-modal-target="#modal-gender" style="color:var(--izi-red); font-weight:bold; text-transform:uppercase; font-size:0.9rem; margin-top:auto;">Read More <i data-lucide="arrow-right" style="width:16px;height:16px;vertical-align:-2px;margin-left:4px;"></i></a>
                </div>

                <!-- Focus Area 4 -->
                <div class="action-card bg-dark-gray" style="border: 1px solid var(--dark-gray); background: var(--dark-gray); display: flex; flex-direction: column;">
                  <i data-lucide="lightbulb" style="width:32px;height:32px;color:var(--izi-red);margin-bottom:1.5rem;"></i>
                  <h3 style="font-size: 1.5rem; margin-bottom: 1rem;">Youth Participation</h3>
                  <p style="font-size: 1rem; opacity: 0.8; margin-bottom: 2rem;">We invest in young people as leaders, coaches, and advocates for equal communities.</p>
                  <a href="#" class="card-link" data-modal-target="#modal-youth" style="color:var(--izi-red); font-weight:bold; text-transform:uppercase; font-size:0.9rem; margin-top:auto;">Read More <i data-lucide="arrow-right" style="width:16px;height:16px;vertical-align:-2px;margin-left:4px;"></i></a>
                </div>

                <!-- Focus Area 5 -->
                <div class="action-card bg-dark-gray" style="border: 1px solid var(--dark-gray); background: var(--dark-gray); display: flex; flex-direction: column;">
                  <i data-lucide="handshake" style="width:32px;height:32px;color:var(--izi-red);margin-bottom:1.5rem;"></i>
                  <h3 style="font-size: 1.5rem; margin-bottom: 1rem;">Community Partnerships</h3>
                  <p style="font-size: 1rem; opacity: 0.8; margin-bottom: 2rem;">We work hand-in-hand to strengthen networks and build long-term local impact.</p>
                  <a href="#" class="card-link" data-modal-target="#modal-partners" style="color:var(--izi-red); font-weight:bold; text-transform:uppercase; font-size:0.9rem; margin-top:auto;">Read More <i data-lucide="arrow-right" style="width:16px;height:16px;vertical-align:-2px;margin-left:4px;"></i></a>
                </div>

            </div>

            <!-- Modals for Focus Areas -->
            <div id="modal-inclusive" class="modal-overlay">
              <div class="modal-content">
                <button class="modal-close"><i data-lucide="x"></i></button>
                <i data-lucide="users" style="width:40px;height:40px;color:var(--izi-red);margin-bottom:1.5rem;"></i>
                <h3 style="font-size: 2rem; margin-bottom: 1rem;">1. Inclusive Sport</h3>
                <p style="font-size: 1.1rem; line-height: 1.7; opacity: 0.9;">We use sport as a tool to build empathy, understanding, and cooperation. Our activities go beyond play - they support learning, connection, and positive transformation in communities.</p>
              </div>
            </div>

            <div id="modal-community" class="modal-overlay">
              <div class="modal-content">
                <button class="modal-close"><i data-lucide="x"></i></button>
                <i data-lucide="globe" style="width:40px;height:40px;color:var(--izi-red);margin-bottom:1.5rem;"></i>
                <h3 style="font-size: 2rem; margin-bottom: 1rem;">2. Inter and Cross-Community Engagement and Dialogue</h3>
                <p style="font-size: 1.1rem; line-height: 1.7; opacity: 0.9;">We create opportunities for children and young people from different backgrounds to meet, interact, and build trust. By bringing communities together in shared spaces, we challenge segregation and strengthen social cohesion.</p>
              </div>
            </div>

            <div id="modal-gender" class="modal-overlay">
              <div class="modal-content">
                <button class="modal-close"><i data-lucide="x"></i></button>
                <i data-lucide="shield" style="width:40px;height:40px;color:var(--izi-red);margin-bottom:1.5rem;"></i>
                <h3 style="font-size: 2rem; margin-bottom: 1rem;">3. Gender Equality and Women’s Empowerment in Sport</h3>
                <p style="font-size: 1.1rem; line-height: 1.7; opacity: 0.9;">We work to remove barriers that limit girls' and young women’s participation in sport. Through dedicated programmes, safe environments, and strong role models, we support confidence, equal access, and leadership pathways.</p>
              </div>
            </div>

            <div id="modal-youth" class="modal-overlay">
              <div class="modal-content">
                <button class="modal-close"><i data-lucide="x"></i></button>
                <i data-lucide="lightbulb" style="width:40px;height:40px;color:var(--izi-red);margin-bottom:1.5rem;"></i>
                <h3 style="font-size: 2rem; margin-bottom: 1rem;">4. Youth Participation and Capacity Building</h3>
                <p style="font-size: 1.1rem; line-height: 1.7; opacity: 0.9;">We invest in young people as leaders, facilitators, coaches, and advocates for more equal communities. Many begin as participants and grow into active changemakers who carry these values into their communities.</p>
              </div>
            </div>

            <div id="modal-partners" class="modal-overlay">
              <div class="modal-content">
                <button class="modal-close"><i data-lucide="x"></i></button>
                <i data-lucide="handshake" style="width:40px;height:40px;color:var(--izi-red);margin-bottom:1.5rem;"></i>
                <h3 style="font-size: 2rem; margin-bottom: 1rem;">5. Community Partnerships and Sustainable Local Impact</h3>
                <p style="font-size: 1.1rem; line-height: 1.7; opacity: 0.9;">We work hand-in-hand with sports schools, clubs, municipalities, and civil society organizations to strengthen networks and build long-term solutions. Our approach ensures that inclusive practice continues beyond individual events or project cycles.</p>
              </div>
            </div>

            <hr style="border:0;height:1px;background:#333;margin:4rem 0;">
            <h2 class="section-title">Programmatic Activities</h2>

            <!-- 1. Education, trainings & capacity building -->
            <div style="margin-bottom: 6rem;">
                <h3 style="font-size: 2.5rem; margin-bottom: 2rem; color: var(--izi-red);">1. Education, trainings & capacity building</h3>
                
                <h4 style="font-size: 1.5rem; margin-bottom: 1rem;">Trainings for coaches, trainers and facilitators (ToT)</h4>
                <p style="font-size: 1.1rem; line-height: 1.7; margin-bottom: 2rem;">As part of our educational program, we are organizing a fairplay training seminar designed for those working on the field with children and youth. This seminar brings together youth sports coaches, teachers, educators, and activists from Bosnia and Herzegovina, Montenegro, Serbia, and Austria to enhance their skills in promoting human rights through sport. The primary goal is to provide skills with profound knowledge and practical tools to work on themes such as reconciliation, gender equality, human rights, and social inclusion. We aim to empower participants to recognize and combat discrimination and to use sports as a medium for dialogue. Following the training, participants become 'multipliers' who transfer the acquired knowledge to their local communities. Trained professionals will later lead Fairplay workshops for children and youth. This seminar is not just about education it is about creating a sustainable regional network of experts.</p>
                
                <h4 style="font-size: 1.5rem; margin-bottom: 1rem;">Workshops for children and youth</h4>
                <p style="font-size: 1.1rem; line-height: 1.7; margin-bottom: 2rem;">Fairplay workshops are designed for children and young people (aged 10-16) who want to learn about sport in a completely new way. Through this program, the sports field becomes an outdoor classroom where key social topics are addressed through games and exercises. In the workshops, we use a methodology that combines practical exercises designed to lead to further discussion and education on human rights, gender equality, reconciliation, and social inclusion. The workshops are conducted by coaches and trained 'multipliers' who have undergone intensive training. In our workshops, participants do not only learn how to score a goal, but how to become advocates for equality and solidarity. Fairplay on the field is the first step toward Fairplay in society!</p>
            </div>

            <!-- 2. Community Sport Programmes & Festivals -->
            <div style="margin-bottom: 6rem;">
                <h3 style="font-size: 2.5rem; margin-bottom: 2rem; color: var(--izi-red);">2. Community Sport Programmes & Festivals</h3>
                
                <h4 style="font-size: 1.5rem; margin-bottom: 1rem;">Mini Van Tour</h4>
                <p style="font-size: 1.1rem; line-height: 1.7; margin-bottom: 2rem;">The Mini Van Tour (MVT) is one of IZI's core programmes and a format we have been developing continuously since 2018. What started as a simple idea, to bring sport directly into communities that rarely have access to inclusive activities, has grown into a long-term, mobile programme implemented across Bosnia and Herzegovina and the Western Balkans. MVT is an outreach-based programme that brings sport, play and learning into public space. We arrive with a van full of sports equipment, games and ideas, and together with local partners turn town squares, parks, school yards and neighbourhood spaces into temporary, inclusive play zones that are open, visible and welcoming to everyone. All MVT activities are inclusive and non-competitive. There are no winners, rankings or eliminations.</p>
                
                <h4 style="font-size: 1.5rem; margin-bottom: 1rem;">Girls' Football Festival</h4>
                <p style="font-size: 1.1rem; line-height: 1.7; margin-bottom: 2rem;">The Girls' Football Festival (GFF) is a regional programme that uses football as a space for connection, learning, and empowerment for girls. It is designed to create safe and inclusive environments where participants can play and grow together. Through sport and accompanying educational activities, GFF promotes equality, confidence, and cooperation, while simultaneously challenging the social barriers that limit girls' participation in sport.</p>
                
                <h4 style="font-size: 1.5rem; margin-bottom: 1rem;">3x3 Streetball Camp / 3x3 basketball festival</h4>
                <p style="font-size: 1.1rem; line-height: 1.7; margin-bottom: 2rem;">Building on years of experience in inclusive sport initiatives, IZI continues to expand its methodology beyond football. The 3x3 Streetball Camp translates the same principles into new contexts. Held in Sarajevo, the first camp brought together more than 150 young participants who were intentionally placed into mixed teams, combining boys and girls across national, ethnic and local lines. The camp concluded with a friendly tournament where every team included girls on the court at all times, reinforcing gender inclusion and fair play.</p>
            </div>

            <!-- 3. Youth participation & local actions -->
            <div style="margin-bottom: 6rem;">
                <h3 style="font-size: 2.5rem; margin-bottom: 2rem; color: var(--izi-red);">3. Youth participation & local actions</h3>
                
                <h4 style="font-size: 1.5rem; margin-bottom: 1rem;">Startup Pool</h4>
                <p style="font-size: 1.1rem; line-height: 1.7; margin-bottom: 2rem;">Start-Up Pool is a programme that supports the development of innovative sport-based initiatives that contribute to social inclusion, equality and intercultural dialogue. It strengthens grassroots efforts and encourages locally driven solutions that respond to real social needs through targeted financial support and programme guidance.</p>

                <h4 style="font-size: 1.5rem; margin-bottom: 1rem;">Youth panels and peer learning activities</h4>
                <p style="font-size: 1.1rem; line-height: 1.7; margin-bottom: 2rem;">These activities create structured spaces where young people can actively contribute, share perspectives and learn from one another. Youth panels bring together young people from different backgrounds. Peer learning supports confidence building, communication skills and cooperation, while reinforcing the value of mutual respect.</p>

                <h4 style="font-size: 1.5rem; margin-bottom: 1rem;">Awareness and advocacy campaigns</h4>
                <p style="font-size: 1.1rem; line-height: 1.7; margin-bottom: 2rem;">IZI develops awareness and advocacy campaigns that make our work and values visible beyond the playing field. Our campaigns grow out of programmes such as the Mini Van Tour and Girls' Football Festival. We use a mix of digital communication, creative content, and public events to reach different audiences and promote fairer practices and inclusive policies.</p>
            </div>

            <!-- 4. Dialogue, networking & cooperation -->
            <div style="margin-bottom: 6rem;">
                <h3 style="font-size: 2.5rem; margin-bottom: 2rem; color: var(--izi-red);">4. Dialogue, networking & cooperation</h3>
                
                <h4 style="font-size: 1.5rem; margin-bottom: 1rem;">Roundtables</h4>
                <p style="font-size: 1.1rem; line-height: 1.7; margin-bottom: 2rem;">IZI organises roundtables as focused spaces for open discussion and exchange between local and regional actors working in sport, youth and community development. These gatherings are designed to be practical and participatory, encouraging honest dialogue.</p>

                <h4 style="font-size: 1.5rem; margin-bottom: 1rem;">Conferences</h4>
                <p style="font-size: 1.1rem; line-height: 1.7; margin-bottom: 2rem;">Conferences provide broader platforms for learning, visibility and advocacy. They connect grassroots experience with regional and international perspectives around shared themes such as inclusive sport, women's football, youth participation and fair play.</p>
            </div>
          </div>
        </section>
        """
    },
    "projects": {
        "title": "Projects - iZi Initiative",
        "h1": "Projects",
        "content": """
        <section class="section-padding bg-deep-black text-white">
          <div class="container-large">
             <p style="font-size: 1.5rem; max-width: 800px; margin-bottom: 3rem;">Browse our current and past projects.</p>

             <div class="project-filters" style="display:flex; gap:1.5rem; margin-bottom: 3rem; flex-wrap:wrap; background: var(--dark-gray); padding: 1.5rem; border-radius: 8px;">
               <div style="display:flex; flex-direction:column; gap:0.5rem; flex:1; min-width: 250px;">
                 <label for="filter-year" style="font-size:0.9rem; font-weight:bold; color:var(--pure-white); text-transform:uppercase;">Filter by Year</label>
                 <select id="filter-year" style="background:#111; color:white; border:1px solid #333; padding:1rem; border-radius:4px; font-family:var(--font-main); outline:none;">
                   <option value="all">All Years</option>
                   <option value="2024">2024</option>
                   <option value="2023">2023</option>
                   <option value="2022">2022</option>
                 </select>
               </div>
               <div style="display:flex; flex-direction:column; gap:0.5rem; flex:1; min-width: 250px;">
                 <label for="filter-focus" style="font-size:0.9rem; font-weight:bold; color:var(--pure-white); text-transform:uppercase;">Filter by Focus</label>
                 <select id="filter-focus" style="background:#111; color:white; border:1px solid #333; padding:1rem; border-radius:4px; font-family:var(--font-main); outline:none;">
                   <option value="all">All</option>
                   <option value="Girls' Clubs">Girls' Clubs</option>
                   <option value="Coach Education">Coach Education</option>
                   <option value="Community Events">Community Events</option>
                 </select>
               </div>
             </div>
             
             <div class="cards-grid-3" style="gap: 2rem;">
                <!-- Projects generated from the huge list -->
                <div class="project-card action-card bg-dark-gray" data-year="all" data-focus="Community Events" style="border: 1px solid var(--dark-gray); background: var(--dark-gray);">
                  <span style="font-size:0.8rem; font-weight:bold; color:var(--izi-red); text-transform:uppercase;">2017-2020</span>
                  <h3 style="margin-top:0.5rem;">Football Zajedno I</h3>
                  <p style="font-size:1rem; opacity:0.8; margin-bottom: 1rem;">Promoting equality and non-discrimination through football.<br><strong>Donors:</strong> FAs of BiH, MNE, SRB; UEFA Hat Trick; ADA.<br><strong>IZI Role:</strong> Lead implementer and local coordination.</p>
                </div>
                
                <div class="project-card action-card bg-dark-gray" data-year="all" data-focus="Community Events" style="border: 1px solid var(--dark-gray); background: var(--dark-gray);">
                  <span style="font-size:0.8rem; font-weight:bold; color:var(--izi-red); text-transform:uppercase;">2018</span>
                  <h3 style="margin-top:0.5rem;">Orphan Cup: "Joy of Children"</h3>
                  <p style="font-size:1rem; opacity:0.8; margin-bottom: 1rem;">Social inclusion through football.<br><strong>Donors:</strong> Austrian Embassy in BiH; FA of BiH.<br><strong>IZI Role:</strong> Implementer and event coordination.</p>
                </div>

                <div class="project-card action-card bg-dark-gray" data-year="all" data-focus="Community Events" style="border: 1px solid var(--dark-gray); background: var(--dark-gray);">
                  <span style="font-size:0.8rem; font-weight:bold; color:var(--izi-red); text-transform:uppercase;">2018</span>
                  <h3 style="margin-top:0.5rem;">Champions Trophy</h3>
                  <p style="font-size:1rem; opacity:0.8; margin-bottom: 1rem;">The largest global football tournament for children.<br><strong>Donors:</strong> Ministry of Culture and Sports of Sarajevo Canton, local sponsors.<br><strong>IZI Role:</strong> Implementer and local event management.</p>
                </div>

                <div class="project-card action-card bg-dark-gray" data-year="2022" data-focus="Community Events" style="border: 1px solid var(--dark-gray); background: var(--dark-gray);">
                  <span style="font-size:0.8rem; font-weight:bold; color:var(--izi-red); text-transform:uppercase;">2021-2024</span>
                  <h3 style="margin-top:0.5rem;">Football Zajedno II (Part 1)</h3>
                  <p style="font-size:1rem; opacity:0.8; margin-bottom: 1rem;">Together for social inclusion and diversity in football.<br><strong>Donors:</strong> FAs of BiH, MNE; UEFA HatTrick; ADA.<br><strong>IZI Role:</strong> Lead implementer and local coordination.</p>
                </div>

                <div class="project-card action-card bg-dark-gray" data-year="2023" data-focus="Girls' Clubs" style="border: 1px solid var(--dark-gray); background: var(--dark-gray);">
                  <span style="font-size:0.8rem; font-weight:bold; color:var(--izi-red); text-transform:uppercase;">June-Oct 2023</span>
                  <h3 style="margin-top:0.5rem;">3x3 Streetball Sarajevo - The Art of Basketball</h3>
                  <p style="font-size:1rem; opacity:0.8; margin-bottom: 1rem;">Young people paint the future through art, culture, and sports.<br><strong>Donors:</strong> UNDP (ReLOaD2), Municipality of Centar Sarajevo.<br><strong>IZI Role:</strong> Lead implementer.</p>
                </div>

                <div class="project-card action-card bg-dark-gray" data-year="2024" data-focus="Coach Education" style="border: 1px solid var(--dark-gray); background: var(--dark-gray);">
                  <span style="font-size:0.8rem; font-weight:bold; color:var(--izi-red); text-transform:uppercase;">Jan 2024 - June 2026</span>
                  <h3 style="margin-top:0.5rem;">SPIN Youth Empower Diverse Youth</h3>
                  <p style="font-size:1rem; opacity:0.8; margin-bottom: 1rem;">Youth participation and inclusion in sport.<br><strong>Donors:</strong> European Commission Erasmus+.<br><strong>IZI Role:</strong> Consortium partner.</p>
                </div>

                <div class="project-card action-card bg-dark-gray" data-year="2024" data-focus="Community Events" style="border: 1px solid var(--dark-gray); background: var(--dark-gray);">
                  <span style="font-size:0.8rem; font-weight:bold; color:var(--izi-red); text-transform:uppercase;">Feb 2024 - Jan 2026</span>
                  <h3 style="margin-top:0.5rem;">Sport Zajedno</h3>
                  <p style="font-size:1rem; opacity:0.8; margin-bottom: 1rem;">Promoting social inclusion and reconciliation through grassroots youth sport.<br><strong>Donors:</strong> European Commission Erasmus+.<br><strong>IZI Role:</strong> Consortium partner.</p>
                </div>

                <div class="project-card action-card bg-dark-gray" data-year="2024" data-focus="Coach Education" style="border: 1px solid var(--dark-gray); background: var(--dark-gray);">
                  <span style="font-size:0.8rem; font-weight:bold; color:var(--izi-red); text-transform:uppercase;">Feb 2024 - Jan 2026</span>
                  <h3 style="margin-top:0.5rem;">Game Changers</h3>
                  <p style="font-size:1rem; opacity:0.8; margin-bottom: 1rem;">Promoting Human Rights and Equality through Sport.<br><strong>Donors:</strong> European Commission.<br><strong>IZI Role:</strong> Local coordination and implementation.</p>
                </div>

                <div class="project-card action-card bg-dark-gray" data-year="all" data-focus="Girls' Clubs" style="border: 1px solid var(--dark-gray); background: var(--dark-gray);">
                  <span style="font-size:0.8rem; font-weight:bold; color:var(--izi-red); text-transform:uppercase;">March - July 2025</span>
                  <h3 style="margin-top:0.5rem;">Football for Unity</h3>
                  <p style="font-size:1rem; opacity:0.8; margin-bottom: 1rem;">Promoting social inclusion of refugee and marginalized children.<br><strong>Donors:</strong> UEFA Hat Trick. Partners: FSCG and UNHCR.<br><strong>IZI Role:</strong> Implementation of MVT stations across 4 cities.</p>
                </div>

                <div class="project-card action-card bg-dark-gray" data-year="2024" data-focus="Community Events" style="border: 1px solid var(--dark-gray); background: var(--dark-gray);">
                  <span style="font-size:0.8rem; font-weight:bold; color:var(--izi-red); text-transform:uppercase;">2024 - 2026</span>
                  <h3 style="margin-top:0.5rem;">Football Zajedno II (Part 2)</h3>
                  <p style="font-size:1rem; opacity:0.8; margin-bottom: 1rem;">Promoting equality and non-discrimination through football.<br><strong>Donors:</strong> FA of Montenegro, UEFA Hat Trick.<br><strong>IZI Role:</strong> Lead implementer / local coordination.</p>
                </div>

                <div class="project-card action-card bg-dark-gray" data-year="all" data-focus="Community Events" style="border: 1px solid var(--dark-gray); background: var(--dark-gray);">
                  <span style="font-size:0.8rem; font-weight:bold; color:var(--izi-red); text-transform:uppercase;">2026 - 2029</span>
                  <h3 style="margin-top:0.5rem;">Sport Together for Peace</h3>
                  <p style="font-size:1rem; opacity:0.8; margin-bottom: 1rem;">Cross-community social inclusion of young people affected by conflicts.<br><strong>Donors:</strong> ERASMUS-SPORT-2025.<br><strong>IZI Role:</strong> Consortium partner.</p>
                </div>

             </div>
          </div>
        </section>
        """
    },
    "stories": {
        "title": "Inspiring Transformations - iZi Initiative",
        "h1": "Inspiring Transformations",
        "content": """
        <section class="section-padding bg-deep-black text-white">
          <div class="container-large">
             <p style="font-size: 1.5rem; max-width: 800px; margin-bottom: 4rem;">Each story represents a life changed, a community empowered, and hope renewed.</p>
             
             <div class="cards-grid-3" style="gap: 2rem;">
             
                <!-- Story 1 -->
                <div class="action-card bg-dark-gray" style="border: 1px solid var(--dark-gray); background: var(--dark-gray);">
                  <div style="display:flex; justify-content:space-between; width:100%; align-items:flex-start;">
                    <span style="font-size:0.8rem; font-weight:bold; color:var(--izi-red); text-transform:uppercase;">Girls' Clubs</span>
                    <span style="font-size:0.8rem; opacity:0.6;"><i data-lucide="map-pin" style="width:14px;height:14px;vertical-align:-2px;"></i> Kakanj</span>
                  </div>
                  <h3 style="margin-top:1.5rem; font-size:1.75rem; margin-bottom:0.25rem;">From shy to playmaker</h3>
                  <h4 style="font-size:1.1rem; margin-bottom:1.5rem; font-weight:500; opacity:0.9;">Mirna, 14</h4>
                  <p style="font-size:1rem; opacity:0.8; margin-bottom: 2rem; line-height:1.6;">Before: rarely joined mixed sessions; no girls' team in town. Action: weekly girls' trainings plus parent outreach; female mentor coach. Result: 18 regular participants; Mirna captains a mixed five-a-side team.</p>
                  <div style="margin-top: auto; border-top: 1px solid rgba(255,255,255,0.1); padding-top: 1rem; width: 100%;">
                    <p style="font-size:0.9rem; font-weight:bold; color:var(--izi-red); margin:0;">Impact: 18 girls now playing regularly</p>
                  </div>
                </div>

                <!-- Story 2 -->
                <div class="action-card bg-dark-gray" style="border: 1px solid var(--dark-gray); background: var(--dark-gray);">
                  <div style="display:flex; justify-content:space-between; width:100%; align-items:flex-start;">
                    <span style="font-size:0.8rem; font-weight:bold; color:var(--izi-red); text-transform:uppercase;">Coach Education</span>
                    <span style="font-size:0.8rem; opacity:0.6;"><i data-lucide="map-pin" style="width:14px;height:14px;vertical-align:-2px;"></i> Tuzla</span>
                  </div>
                  <h3 style="margin-top:1.5rem; font-size:1.75rem; margin-bottom:0.25rem;">Coach becomes champion</h3>
                  <h4 style="font-size:1.1rem; margin-bottom:1.5rem; font-weight:500; opacity:0.9;">Benjamin, 32</h4>
                  <p style="font-size:1rem; opacity:0.8; margin-bottom: 2rem; line-height:1.6;">A youth club coach skeptical about mixed-gender sessions attended our training workshop. After learning inclusive coaching methods and conflict-sensitive facilitation, he transformed his approach. Now his club runs three weekly mixed sessions and serves as a training site for other coaches.</p>
                  <div style="margin-top: auto; border-top: 1px solid rgba(255,255,255,0.1); padding-top: 1rem; width: 100%;">
                    <p style="font-size:0.9rem; font-weight:bold; color:var(--izi-red); margin:0;">Impact: 3 inclusive sessions weekly, mentor to 5 new coaches</p>
                  </div>
                </div>

                <!-- Story 3 -->
                <div class="action-card bg-dark-gray" style="border: 1px solid var(--dark-gray); background: var(--dark-gray);">
                  <div style="display:flex; justify-content:space-between; width:100%; align-items:flex-start;">
                    <span style="font-size:0.8rem; font-weight:bold; color:var(--izi-red); text-transform:uppercase;">Community</span>
                    <span style="font-size:0.8rem; opacity:0.6;"><i data-lucide="map-pin" style="width:14px;height:14px;vertical-align:-2px;"></i> Zenica</span>
                  </div>
                  <h3 style="margin-top:1.5rem; font-size:1.75rem; margin-bottom:0.25rem;">Community comes together</h3>
                  <h4 style="font-size:1.1rem; margin-bottom:1.5rem; font-weight:500; opacity:0.9;">Zenica Youth Club</h4>
                  <p style="font-size:1rem; opacity:0.8; margin-bottom: 2rem; line-height:1.6;">This club was struggling with declining membership and community engagement. Through our Community Match Day program, they organized a festival combining football, local arts, and neighborhood service. The event attracted 200 participants and re-energized the club.</p>
                  <div style="margin-top: auto; border-top: 1px solid rgba(255,255,255,0.1); padding-top: 1rem; width: 100%;">
                    <p style="font-size:0.9rem; font-weight:bold; color:var(--izi-red); margin:0;">Impact: 200 participants, renewed community support</p>
                  </div>
                </div>

                <!-- Story 4 -->
                <div class="action-card bg-dark-gray" style="border: 1px solid var(--dark-gray); background: var(--dark-gray);">
                  <div style="display:flex; justify-content:space-between; width:100%; align-items:flex-start;">
                    <span style="font-size:0.8rem; font-weight:bold; color:var(--izi-red); text-transform:uppercase;">Youth Leadership</span>
                    <span style="font-size:0.8rem; opacity:0.6;"><i data-lucide="map-pin" style="width:14px;height:14px;vertical-align:-2px;"></i> Mostar</span>
                  </div>
                  <h3 style="margin-top:1.5rem; font-size:1.75rem; margin-bottom:0.25rem;">Youth leader emerges</h3>
                  <h4 style="font-size:1.1rem; margin-bottom:1.5rem; font-weight:500; opacity:0.9;">Lejla, 17</h4>
                  <p style="font-size:1rem; opacity:0.8; margin-bottom: 2rem; line-height:1.6;">A participant in our Youth Leadership Academy, Lejla used her micro-grant to establish a girls' football program in her neighborhood. Within six months, she recruited 25 girls and secured partnerships with two local schools.</p>
                  <div style="margin-top: auto; border-top: 1px solid rgba(255,255,255,0.1); padding-top: 1rem; width: 100%;">
                    <p style="font-size:0.9rem; font-weight:bold; color:var(--izi-red); margin:0;">Impact: 25 girls enrolled, 2 school partnerships</p>
                  </div>
                </div>

                <!-- Story 5 -->
                <div class="action-card bg-dark-gray" style="border: 1px solid var(--dark-gray); background: var(--dark-gray);">
                  <div style="display:flex; justify-content:space-between; width:100%; align-items:flex-start;">
                    <span style="font-size:0.8rem; font-weight:bold; color:var(--izi-red); text-transform:uppercase;">Girls' Clubs</span>
                    <span style="font-size:0.8rem; opacity:0.6;"><i data-lucide="map-pin" style="width:14px;height:14px;vertical-align:-2px;"></i> Banja Luka</span>
                  </div>
                  <h3 style="margin-top:1.5rem; font-size:1.75rem; margin-bottom:0.25rem;">Breaking barriers</h3>
                  <h4 style="font-size:1.1rem; margin-bottom:1.5rem; font-weight:500; opacity:0.9;">Banja Luka Girls' Team</h4>
                  <p style="font-size:1rem; opacity:0.8; margin-bottom: 2rem; line-height:1.6;">When we started working with this community, there was resistance to girls playing football. Through parent workshops, demonstration sessions, and persistent outreach, attitudes shifted. Today the girls' team has 30 members and competes in regional festivals.</p>
                  <div style="margin-top: auto; border-top: 1px solid rgba(255,255,255,0.1); padding-top: 1rem; width: 100%;">
                    <p style="font-size:0.9rem; font-weight:bold; color:var(--izi-red); margin:0;">Impact: 30 team members, competing regionally</p>
                  </div>
                </div>

                <!-- Story 6 -->
                <div class="action-card bg-dark-gray" style="border: 1px solid var(--dark-gray); background: var(--dark-gray);">
                  <div style="display:flex; justify-content:space-between; width:100%; align-items:flex-start;">
                    <span style="font-size:0.8rem; font-weight:bold; color:var(--izi-red); text-transform:uppercase;">Community</span>
                    <span style="font-size:0.8rem; opacity:0.6;"><i data-lucide="map-pin" style="width:14px;height:14px;vertical-align:-2px;"></i> Kladanj</span>
                  </div>
                  <h3 style="margin-top:1.5rem; font-size:1.75rem; margin-bottom:0.25rem;">Rural transformation</h3>
                  <h4 style="font-size:1.1rem; margin-bottom:1.5rem; font-weight:500; opacity:0.9;">Village of Kladanj</h4>
                  <p style="font-size:1rem; opacity:0.8; margin-bottom: 2rem; line-height:1.6;">Our mobile training program brought inclusive football to this rural village with limited sports infrastructure. Local volunteers were trained, equipment was donated, and now the village runs weekly sessions for 40 youth from surrounding areas.</p>
                  <div style="margin-top: auto; border-top: 1px solid rgba(255,255,255,0.1); padding-top: 1rem; width: 100%;">
                    <p style="font-size:0.9rem; font-weight:bold; color:var(--izi-red); margin:0;">Impact: 40 youth participating weekly</p>
                  </div>
                </div>
                
             </div>
          </div>
        </section>
        """
    },
    "news": {
        "title": "News & Updates - iZi Initiative",
        "h1": "News & Updates",
        "content": """
        <section class="section-padding bg-deep-black text-white">
          <div class="container-large">
             <div class="updates-grid" style="grid-template-columns: 3fr 1fr;">
                <div>
                   <h2 class="section-badge">Latest Posts</h2>
                   <article class="news-item" style="margin-bottom: 4rem;">
                     <!-- Placeholder, standard news layout -->
                     <h3 style="font-size: 2rem;">No posts currently available.</h3>
                   </article>
                </div>
             </div>
          </div>
        </section>
        """
    },
    "partners": {
        "title": "Partners - iZi Initiative",
        "h1": "Partners",
        "content": """
        <section class="section-padding bg-deep-black text-white">
          <div class="container-large">
            <h2 class="section-badge">Partnerships</h2>
            
            <h3 style="font-size: 1.5rem; margin-bottom: 1rem; color: var(--izi-red);">Funders</h3>
            <p style="font-size: 1.2rem; margin-bottom: 3rem;">UEFA, EU, Erasmus+, FA MNE, FA BIH, UNDP, City of Sarajevo.</p>

            <h3 style="font-size: 1.5rem; margin-bottom: 1rem; color: var(--izi-red);">Partners</h3>
            <p style="font-size: 1.2rem; margin-bottom: 3rem; line-height: 1.8;">VIDC fairplay, YIHR, ATINA, OBOJENA KLAPA, ZAGREB 041, Foundation for Freedom (FUNDACJA DLA WOLNOSCI), Sport Inclusion Network (SPIN) (Austria), City of Bijeljina, KFV Pristina, FA Ireland, FA Northern Ireland, University Thessaloniki, Donegal Local Sport Partnership, LIIKKUKAA - Sports For All, Huis voor Beweging, UISP Nazionale, Camino gGmbH, Sindicato dos Jogadores.</p>
            
            <p style="text-align:center; font-size:0.9rem; margin-bottom: 4rem; color:#888;">Logos used with permission.</p>

          </div>
        </section>
        """
    },
    "stories": {
        "title": "Success Stories - iZi Initiative",
        "h1": "Success Stories",
        "content": "<script>window.location.replace('/');</script>" # Disabled temporarily as requested
    },
    "resources": {
        "title": "Resources - iZi Initiative",
        "h1": "Resources",
        "content": """
        <section class="section-padding bg-deep-black text-white">
          <div class="container-large">
            <h2 class="section-badge" id="resources">Education and Manuals</h2>
            <p style="font-size: 1.25rem; max-width: 800px; margin-bottom: 2rem;">Fairplay methodologies and educational resources adapt to grassroots work across the region.</p>
            
            <div style="background:var(--dark-gray); padding: 2rem; border-radius:8px; margin-bottom: 4rem;">
               <h3 style="font-size:1.8rem; margin-bottom:1rem;">Fairplay Education</h3>
               <p style="margin-bottom: 1.5rem;">Access the comprehensive Fairplay education materials here.</p>
               <a href="https://www.fairplay-education.at/en/" target="_blank" class="btn btn-red">Visit fairplay-education.at ↗</a>
            </div>

            <h3 style="font-size: 1.5rem; margin-bottom: 1rem; color: var(--izi-red);">Reports & Publications</h3>
            <ul style="list-style: none; display: flex; flex-direction: column; gap: 1rem;">
                <li><a href="#" style="text-decoration: underline;">Basketball Report (PDF)</a></li>
                <li><a href="#" style="text-decoration: underline;">Girls Football Festival Report (PDF)</a></li>
                <li><a href="#" style="text-decoration: underline;">SPIN Project Insights (PDF)</a></li>
            </ul>

            <h3 style="font-size: 1.5rem; margin-top: 4rem; margin-bottom: 1rem; color: var(--izi-red);">Support our work - Services</h3>
            <p style="font-size: 1.2rem;">Equipment rental (Streetkick, microsoccer, etc.)</p>
          </div>
        </section>
        """
    },
    "contact": {
        "title": "Contact - iZi Initiative",
        "h1": "Contact Us",
        "content": """
        <section class="section-padding bg-deep-black text-white">
          <div class="container-large" style="text-align:center;">
             <p style="font-size: 1.5rem; max-width: 800px; margin: 0 auto;">Please use the form in the footer below to get in touch with us.</p>
          </div>
        </section>
        """
    },
    "privacy": {
        "title": "Privacy Policy - iZi Initiative",
        "h1": "Privacy Policy",
        "content": "<section class='section-padding bg-deep-black text-white'><div class='container-large'><p>Brief statement regarding privacy and data collection for iZi Initiative activities.</p></div></section>"
    },
    "transparency": {
        "title": "Transparency - iZi Initiative",
        "h1": "Transparency",
        "content": "<section class='section-padding bg-deep-black text-white'><div class='container-large'><p>Annual summary of activities and partners. Commitment to open reporting.</p></div></section>"
    }
}

# The header and footer HTML to wrap around the content
def generate_html(title, h1, content):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700;800;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/style.css">
  <script src="https://unpkg.com/lucide@latest"></script>
</head>
<body class="bg-deep-black text-white">

  <!-- HEADER -->
  <header class="site-header" style="background:var(--deep-black);">
    <div class="header-inner container-large">
      <div class="logo">
        <a href="/">iZi Initiative</a>
      </div>
      <nav class="main-nav" aria-label="Main Navigation">
        <ul>
          <li><a href="/about">Who We Are</a></li>
          <li><a href="/work">What We Do</a></li>
          <li><a href="/projects">Projects</a></li>
          <li><a href="/stories">Success Stories</a></li>
          <li><a href="/news">News</a></li>
          <li><a href="/partners">Partners</a></li>
          <li><a href="/resources">Resources</a></li>
        </ul>
      </nav>
      <div class="header-cta">
        <a href="#contact" class="btn btn-red" aria-label="Get Involved with iZi">Get Involved <i data-lucide="arrow-right" style="width:16px;height:16px;margin-left:0.5rem;vertical-align:-2px;"></i></a>
      </div>
    </div>
  </header>

  <main style="padding-top: var(--header-height);">
    <section class="page-header" style="background:var(--deep-black); border-bottom: 1px solid #222; padding: 6rem 0 3rem;">
       <div class="container-large">
          <h1 style="font-size: clamp(3rem, 6vw, 5rem); color: var(--pure-white);">{h1}</h1>
       </div>
    </section>
    
    {content}
  </main>

  <!-- GLOBAL FOOTER -->
  <footer id="contact" class="global-footer">
    <div class="container-large">
      <div class="footer-grid">
        
        <!-- Contact Info -->
        <div class="footer-contact">
          <h2 class="footer-heading">Get in Touch</h2>
          <address class="contact-details">
            <p><a href="mailto:office@izi.ba" style="display:flex;align-items:center;gap:0.5rem;"><i data-lucide="mail" style="width:18px;height:18px;"></i> office@izi.ba</a></p>
            <p style="display:flex;align-items:center;gap:0.5rem;margin-top:0.5rem;"><i data-lucide="map-pin" style="width:18px;height:18px;"></i> Sarajevo, Bosnia and Herzegovina</p>
          </address>
          <div class="social-links" style="margin-top:2rem;">
            <a href="https://www.instagram.com/izi.inicijativa/" target="_blank" aria-label="Instagram" style="display:flex;align-items:center;gap:0.5rem;"><i data-lucide="instagram" style="width:20px;height:20px;"></i> Instagram</a>
            <a href="https://www.facebook.com/" target="_blank" aria-label="Facebook" style="display:flex;align-items:center;gap:0.5rem;"><i data-lucide="facebook" style="width:20px;height:20px;"></i> Facebook</a>
          </div>
        </div>

        <!-- Contact Form -->
        <div class="footer-form-container">
          <form class="contact-form" action="#" method="POST">
            <div class="form-group">
              <label for="name" class="sr-only">Name</label>
              <input type="text" id="name" name="name" placeholder="Name" required aria-required="true">
            </div>
            <div class="form-group">
              <label for="email" class="sr-only">Email</label>
              <input type="email" id="email" name="email" placeholder="Email" required aria-required="true">
            </div>
             <div class="form-group full-width">
              <label for="message" class="sr-only">Message</label>
              <textarea id="message" name="message" rows="4" placeholder="Message" required aria-required="true"></textarea>
            </div>
            <button type="submit" class="btn btn-red form-submit" style="color:white !important;">Send Message</button>
          </form>
        </div>

      </div>

      <!-- Legal & Copyright -->
      <div class="footer-bottom">
        <p class="microcopy">Built with communities across Bosnia and Herzegovina. &copy; 2026 iZi Initiative. All rights reserved.</p>
        <div class="legal-links">
          <a href="/privacy">Privacy Policy</a>
          <a href="/transparency">Transparency</a>
        </div>
      </div>
    </div>
  </footer>

  <script>
    lucide.createIcons();
  </script>
</body>
</html>
'''

for slug, data in pages.items():
    dir_path = os.path.join(base_dir, slug)
    os.makedirs(dir_path, exist_ok=True)
    file_path = os.path.join(dir_path, "index.html")
    with open(file_path, "w") as f:
        f.write(generate_html(data["title"], data["h1"], data["content"]))

print("Pages scaffolded successfully with all new content.")

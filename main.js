// Wait for DOM to load
document.addEventListener('DOMContentLoaded', () => {

  // --- 1. GSAP Hero Animations & Scrollytelling ---
  gsap.registerPlugin(ScrollTrigger);

  // Initial enter animation for hero content
  const heroTl = gsap.timeline();
  heroTl.from(".hero-title", {
    y: 80,
    opacity: 0,
    duration: 1.2,
    ease: "power4.out",
    delay: 0.2
  })
    .from(".hero-subtitle", {
      y: 30,
      opacity: 0,
      duration: 1,
      ease: "power3.out"
    }, "-=0.8")
    .from(".hero-actions .btn", {
      y: 20,
      opacity: 0,
      duration: 0.8,
      ease: "power3.out",
      stagger: 0.1
    }, "-=0.6");

  // Removed pin:true to avoid the severe scrolling overlap bug on the hero section.
  // Instead, just using a simple parallax fade.
  const heroScrollTl = gsap.timeline({
    scrollTrigger: {
      trigger: "#hero",
      start: "top top",
      end: "bottom top",
      scrub: 1
    }
  });

  heroScrollTl.to(".hero-media", {
    yPercent: 30,
    opacity: 0.2,
    ease: "none"
  }, 0)
    .to(".hero-content", {
      y: -150,
      opacity: 0,
      ease: "none"
    }, 0);


  // --- 2. Impact Section Counter Animation ---
  const counters = document.querySelectorAll('.counter');

  const formatNumber = (num) => {
    return num.toString().replace(/(\d)(?=(\d{3})+(?!\d))/g, '$1,');
  };

  counters.forEach(counter => {
    const target = parseInt(counter.getAttribute('data-target'));
    const obj = { val: 0 };

    gsap.to(obj, {
      val: target,
      duration: 2.5,
      ease: "power3.out",
      scrollTrigger: {
        trigger: ".stats-grid",
        start: "top 85%", // Trigger slightly earlier
        once: true
      },
      onUpdate: () => {
        counter.innerHTML = formatNumber(Math.floor(obj.val));
      }
    });
  });

  // --- 3. Swiper Initialization ---
  if (typeof Swiper !== 'undefined') {
    const swiper = new Swiper('.newsSwiper', {
      slidesPerView: 1,
      spaceBetween: 30,
      navigation: {
        nextEl: '.news-next-btn',
        prevEl: '.news-prev-btn',
      },
      breakpoints: {
        640: {
          slidesPerView: 2,
        },
        1024: {
          slidesPerView: 3,
        }
      }
    });
  }

  // --- 4. Interactive Map (Leaflet) ---
  const mapCenter = [44.0, 17.8];

  const map = L.map('map', {
    zoomControl: false,
    scrollWheelZoom: false
  }).setView(mapCenter, 7);

  // Base Map Layer (Using Light mode map for better contrast as requested)
  L.tileLayer('https://{s}.basemaps.cartocdn.com/light_all/{z}/{x}/{y}{r}.png', {
    attribution: '&copy; OpenStreetMap contributors',
    subdomains: 'abcd',
    maxZoom: 20
  }).addTo(map);

  // Add zoom control explicitly to bottom right
  L.control.zoom({
      position: 'bottomright'
  }).addTo(map);

  // Custom IZI Red Icon
  const iziIcon = L.divIcon({
    className: 'izi-marker',
    html: `<svg width="16" height="16" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
            <circle cx="12" cy="12" r="10" fill="#C8102E" />
            <circle cx="12" cy="12" r="4" fill="#FFFFFF" />
           </svg>`,
    iconSize: [16, 16],
    iconAnchor: [8, 8],
    popupAnchor: [0, -10]
  });

  // Comprehensive Location Data
  const locations = [
    { city: "Zenica, BiH", type: "MVT BiH", year: "2018", lat: 44.2017, lng: 17.904, url: "" },
    { city: "Sarajevo, BiH", type: "Multiple Activities", year: "2018-2025", lat: 43.8563, lng: 18.4131, url: "" },
    { city: "Mostar, BiH", type: "Multiple Activities", year: "2018-2025", lat: 43.3438, lng: 17.8078, url: "" },
    { city: "Herceg Novi, MNE", type: "MVT", year: "2018", lat: 42.4531, lng: 18.5375, url: "" },
    { city: "Kotor, MNE", type: "MVT", year: "2018", lat: 42.4247, lng: 18.7712, url: "" },
    { city: "Novi Pazar, SRB", type: "MVT", year: "2018", lat: 43.1367, lng: 20.5122, url: "" },
    { city: "Vranje, SRB", type: "MVT", year: "2018", lat: 42.5514, lng: 21.8953, url: "" },
    { city: "Bijeljina, BiH", type: "Workshops / MVT", year: "2018-2025", lat: 44.7553, lng: 19.2139, url: "https://www.instagram.com/footballzajedno/p/CUGcKyMIZcZ/" },
    { city: "Trebinje, BiH", type: "Workshops / MVT", year: "2018-2021", lat: 42.7108, lng: 18.3497, url: "https://www.instagram.com/footballzajedno/p/CUSLWavNOkL/" },
    { city: "Konjic, BiH", type: "Methods of Fairplay", year: "June 2021", lat: 43.6515, lng: 17.9608, url: "" },
    { city: "Gornji Vakuf-Uskoplje, BiH", type: "MVT / EWOS", year: "2021-2025", lat: 43.9392, lng: 17.5881, url: "https://www.instagram.com/p/DAqRqUgtdF3/" },
    { city: "Ferlach, Austria", type: "MVT", year: "2021-2025", lat: 46.5278, lng: 14.3014, url: "https://www.instagram.com/footballzajedno/p/CUDefhyl-6h/" },
    { city: "Bar, MNE", type: "MVT / FFU", year: "2021-2025", lat: 42.0932, lng: 19.1003, url: "https://www.instagram.com/footballzajedno/p/CUXayaUNVjX/" },
    { city: "Cetinje, MNE", type: "MVT", year: "Sept 2021", lat: 42.3931, lng: 18.9116, url: "https://www.instagram.com/footballzajedno/p/CUiZkKUN3li/" },
    { city: "Tivat, MNE", type: "Tournament / MVT", year: "2021-2023", lat: 42.4364, lng: 18.6312, url: "https://www.instagram.com/p/CVhsblHtxG2/" },
    { city: "Prijedor, BiH", type: "Startup Pool", year: "2021", lat: 44.9799, lng: 16.714, url: "https://www.instagram.com/footballzajedno/p/CV0ie_VNgFp/" },
    { city: "Bugojno, BiH", type: "Startup / Grassroots Week", year: "2021-2024", lat: 44.0573, lng: 17.4516, url: "https://www.instagram.com/p/DAqmHEWt7Bz/" },
    { city: "Ilijaš, BiH", type: "Startup Pool", year: "2021", lat: 43.9515, lng: 18.2673, url: "https://www.instagram.com/footballzajedno/p/CaiNyDoMUHe/" },
    { city: "Vogošća, BiH", type: "Startup Pool", year: "2021", lat: 43.9015, lng: 18.3444, url: "https://www.instagram.com/footballzajedno/p/Ca717nfs9Be/" },
    { city: "Visoko, BiH", type: "Activity", year: "Nov 2021", lat: 43.9889, lng: 18.1781, url: "https://www.instagram.com/footballzajedno/p/CcOJDqRs8WW/" },
    { city: "Makaljenovac, BiH", type: "Activity", year: "Feb 2022", lat: 44.7183, lng: 18.0683, url: "https://www.instagram.com/footballzajedno/p/CaS1b5lMeKH/" },
    { city: "Vienna, Austria", type: "GFF / Kick Off", year: "2022-2024", lat: 48.2082, lng: 16.3738, url: "https://www.instagram.com/p/CfOf-EbDNpH/" },
    { city: "Timişoara, Romania", type: "Activity", year: "Sept 2022", lat: 45.7489, lng: 21.2087, url: "https://www.instagram.com/p/CigEu_tMF5C/" },
    { city: "Dublin, Ireland", type: "Visiting FAI", year: "Sept 2022", lat: 53.3498, lng: -6.2603, url: "https://www.instagram.com/p/CuZJbSWMg17/" },
    { city: "Belfast, Northern Ireland", type: "Partner Meeting", year: "Sept 2022", lat: 54.5973, lng: -5.9301, url: "" },
    { city: "Podgorica, MNE", type: "Startup / Seminars", year: "2022-2025", lat: 42.4411, lng: 19.2636, url: "https://www.instagram.com/footballzajedno/p/Cmq2kmcKMtv/" },
    { city: "Tešanj, BiH", type: "Startup Pool", year: "2022-2023", lat: 44.612, lng: 17.986, url: "https://www.instagram.com/footballzajedno/p/CoxTbzjrhsa/" },
    { city: "Maglaj, BiH", type: "Startup / Workshop", year: "2022-2023", lat: 44.5469, lng: 18.1009, url: "https://www.instagram.com/footballzajedno/p/Cra5U7LNMAU/" },
    { city: "Semizovac, BiH", type: "Startup / Workshop", year: "2022-2024", lat: 43.9213, lng: 18.3371, url: "https://www.instagram.com/footballzajedno/p/CpA7ifQL6TY/" },
    { city: "Brčko, BiH", type: "Startup Pool", year: "2022", lat: 44.8728, lng: 18.8083, url: "https://www.instagram.com/footballzajedno/p/CqFozlQlac0/" },
    { city: "Kladanj, BiH", type: "Startup / EWOS", year: "2022-2025", lat: 44.2269, lng: 18.6925, url: "https://www.instagram.com/p/DPbSH25jR6n/" },
    { city: "Bihać, BiH", type: "Startup Pool", year: "2022-2023", lat: 44.8169, lng: 15.8708, url: "https://www.instagram.com/footballzajedno/p/CvE5mHttDCK/" },
    { city: "Vareš, BiH", type: "Startup Pool", year: "2022", lat: 44.1643, lng: 18.3283, url: "" },
    { city: "Rožaje, MNE", type: "Workshop / Startup", year: "2023", lat: 42.8427, lng: 20.1668, url: "https://www.instagram.com/footballzajedno/p/CrLLiHLNIeg/" },
    { city: "Ljubinje, BiH", type: "MVT", year: "2023", lat: 42.9515, lng: 18.0833, url: "https://www.instagram.com/footballzajedno/reel/Cs7A_D5A0m0/" },
    { city: "Brodarevo, SRB", type: "MVT", year: "2023", lat: 43.2201, lng: 19.7288, url: "https://www.instagram.com/footballzajedno/p/CtJrrmCsmsp/" },
    { city: "Parag, Croatia", type: "MVT", year: "2023", lat: 46.38, lng: 16.42, url: "https://www.instagram.com/footballzajedno/p/CtQ4gzusj8t/" },
    { city: "Graz, Austria", type: "MVT", year: "2023", lat: 47.0707, lng: 15.4395, url: "https://www.instagram.com/fairplay_initiative/p/CtR4_uEsDuu/" },
    { city: "Cologne, Germany", type: "Football 3 Education", year: "Dec 2023", lat: 50.9375, lng: 6.9603, url: "https://www.instagram.com/p/COXOMPQMZAc/" },
    { city: "Ključ, BiH", type: "Startup / MVT", year: "2023-2025", lat: 44.5323, lng: 16.7766, url: "https://www.instagram.com/footballzajedno/p/C5xxVINs3oF/" },
    { city: "Danilovgrad, MNE", type: "Startup Pool", year: "2023", lat: 42.5532, lng: 19.1066, url: "https://www.instagram.com/footballzajedno/p/C7wkn6Ts2rb/" },
    { city: "Doboj, BiH", type: "Startup / EWOS", year: "2023-2025", lat: 44.7314, lng: 18.0863, url: "https://www.instagram.com/p/DAqjAtkNUBP/" },
    { city: "Višegrad, BiH", type: "Startup Pool", year: "2023", lat: 43.7827, lng: 19.2925, url: "https://www.instagram.com/footballzajedno/p/C8FD2lytHHO/" },
    { city: "Čajniče, BiH", type: "Startup Pool", year: "2023", lat: 43.5574, lng: 19.0718, url: "https://www.instagram.com/footballzajedno/p/C8Me54CMn9z/" },
    { city: "Olovo, BiH", type: "Startup Pool", year: "2023", lat: 44.1278, lng: 18.5802, url: "https://www.instagram.com/footballzajedno/p/C8Mi2xpsh0A/" },
    { city: "Prnjavor, BiH", type: "Startup / EWOS", year: "2023-2025", lat: 44.8697, lng: 17.6622, url: "https://www.instagram.com/footballzajedno/p/C8ZUe9jMR1n/" },
    { city: "Banja Luka, BiH", type: "Startup Pool", year: "2023", lat: 44.7722, lng: 17.191, url: "https://www.instagram.com/footballzajedno/p/C8ZhbL7sg81/" },
    { city: "Budva, MNE", type: "FZ Academy", year: "March 2024", lat: 42.2911, lng: 18.8403, url: "https://www.instagram.com/p/C4vcae3tppY/" },
    { city: "Zagreb, Croatia", type: "Partner Meeting / MVT", year: "2024-2025", lat: 45.815, lng: 15.9819, url: "https://www.instagram.com/p/C5eH20Do9ZF/" },
    { city: "Ajdinovići, BiH", type: "Training Camp", year: "May 2024", lat: 44.0833, lng: 18.55, url: "https://www.instagram.com/p/C7Gpn7IAgfL/" },
    { city: "Banovići, BiH", type: "GC Workshop", year: "August 2024", lat: 44.4056, lng: 18.5264, url: "https://www.instagram.com/izi.inicijativa/p/DBbbQaAMhm8/" },
    { city: "Rome, Italy", type: "Youth Training Academy", year: "Oct 2024", lat: 41.9028, lng: 12.4964, url: "https://www.instagram.com/p/DA74KC5s7Xb/" },
    { city: "Bileća, BiH", type: "MVT", year: "Nov 2024", lat: 42.8767, lng: 18.4281, url: "https://www.instagram.com/p/DCUOS_XMOM7/" },
    { city: "Belgrade, SRB", type: "European Training", year: "Nov 2024", lat: 44.8125, lng: 20.4612, url: "" },
    { city: "Domanovići, BiH", type: "EWOS", year: "Sept 2025", lat: 43.149, lng: 17.778, url: "https://www.instagram.com/p/DO_hTWeDPXA/" },
    { city: "Stolac, BiH", type: "Handball Tournament", year: "Sept 2025", lat: 43.0844, lng: 17.958, url: "" },
    { city: "Novi Travnik, BiH", type: "Volleyball Connects", year: "Sept 2025", lat: 44.1706, lng: 17.6585, url: "https://www.instagram.com/p/DPUIIscjWVt/" },
    { city: "Nevesinje, BiH", type: "Cycling Event", year: "Sept 2025", lat: 43.2592, lng: 18.1132, url: "https://www.instagram.com/p/DPbk8BSDIr1/" },
    { city: "Nikšić, MNE", type: "FZ Workshop / MVT", year: "Sept 2025", lat: 42.7731, lng: 18.9445, url: "" },
    { city: "Gradiška, BiH", type: "MVT", year: "2025", lat: 45.1444, lng: 17.2544, url: "https://www.instagram.com/p/DO-6FX9jSom/" },
    { city: "Bujanovac, SRB", type: "MVT", year: "2025", lat: 42.4633, lng: 21.7611, url: "https://www.instagram.com/p/DPW57g_jQ4z/" },
    { city: "Prishtina, Kosovo", type: "MVT", year: "2025", lat: 42.6629, lng: 21.1655, url: "https://www.instagram.com/p/DPbn2Z9jCJa/" },
    { city: "Plav, MNE", type: "MVT", year: "2025", lat: 42.5962, lng: 19.9455, url: "https://www.instagram.com/p/DPtOF9sDQ1g/" }
  ];

  // Add Pins to Map
  locations.forEach(loc => {
    // Generate Popup Content from JSON
    const popupContent = `
      <div class="popup-info">
        <h3 style="font-family:'Inter',sans-serif;font-weight:800;font-size:1.2rem;margin-bottom:4px;">${loc.city}</h3>
        <p style="margin-bottom:8px;font-size:0.9rem;color:#ccc;">${loc.type} &middot; ${loc.year}</p>
        ${loc.url ? `<a href="${loc.url}" target="_blank" style="color:#C8102E;font-weight:700;text-transform:uppercase;font-size:0.8rem;letter-spacing:0.05em;border-bottom:1px solid currentColor;">View on Instagram ↗</a>` : ''}
      </div>
    `;

    L.marker([loc.lat, loc.lng], { icon: iziIcon })
      .addTo(map)
      .bindPopup(popupContent, {
        className: 'izi-popup',
        minWidth: 200,
        closeButton: false
      });
  });

  L.control.zoom({ position: 'bottomright' }).addTo(map);

  // --- Focus Area Modals ---
  document.querySelectorAll('[data-modal-target]').forEach(button => {
    button.addEventListener('click', (e) => {
      e.preventDefault();
      const targetSelector = button.getAttribute('data-modal-target');
      const targetModal = document.querySelector(targetSelector);
      if (targetModal) {
        targetModal.classList.add('active');
        document.body.style.overflow = 'hidden';
      }
    });
  });

  document.querySelectorAll('.modal-close, .modal-overlay').forEach(el => {
    el.addEventListener('click', (e) => {
      if (e.target === el || el.closest('.modal-close')) {
        const overlay = el.closest('.modal-overlay');
        if (overlay) {
          overlay.classList.remove('active');
          document.body.style.overflow = '';
        }
      }
    });
  });

  // --- Projects Filtering Logic ---
  const yearFilter = document.getElementById('filter-year');
  const focusFilter = document.getElementById('filter-focus');
  const projectCards = document.querySelectorAll('.project-card');

  function filterProjects() {
    if (!projectCards.length) return;

    const selectedYear = yearFilter ? yearFilter.value : 'all';
    const selectedFocus = focusFilter ? focusFilter.value : 'all';

    projectCards.forEach(card => {
      const cardYear = card.getAttribute('data-year') || 'all';
      const cardFocus = card.getAttribute('data-focus') || 'all';

      const matchYear = selectedYear === 'all' || cardYear === selectedYear;
      const matchFocus = selectedFocus === 'all' || cardFocus === selectedFocus;

      if (matchYear && matchFocus) {
        card.style.display = 'flex';
        gsap.fromTo(card, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.3 });
      } else {
        card.style.display = 'none';
      }
    });
  }

  if (yearFilter) yearFilter.addEventListener('change', filterProjects);
  if (focusFilter) focusFilter.addEventListener('change', filterProjects);

});

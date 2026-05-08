(function() {
    const canvas = document.createElement('canvas');
    const hero = document.querySelector('.constellation-bg');
    if (!hero) return;
    hero.appendChild(canvas);
    const ctx = canvas.getContext('2d');
    let particles = [];
    let mouse = { x: -1000, y: -1000 };
    const PARTICLE_COUNT = 80;
    const CONNECT_DIST = 150;
    const MOUSE_DIST = 200;

    function resize() {
        canvas.width = hero.parentElement.offsetWidth;
        canvas.height = hero.parentElement.offsetHeight;
    }
    resize();
    window.addEventListener('resize', resize);

    hero.parentElement.addEventListener('mousemove', e => {
        const rect = hero.parentElement.getBoundingClientRect();
        mouse.x = e.clientX - rect.left;
        mouse.y = e.clientY - rect.top;
    });

    for (let i = 0; i < PARTICLE_COUNT; i++) {
        particles.push({
            x: Math.random() * canvas.width,
            y: Math.random() * canvas.height,
            vx: (Math.random() - 0.5) * 0.5,
            vy: (Math.random() - 0.5) * 0.5,
            r: Math.random() * 2 + 1,
        });
    }

    function animate() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        particles.forEach(p => {
            p.x += p.vx;
            p.y += p.vy;
            if (p.x < 0 || p.x > canvas.width) p.vx *= -1;
            if (p.y < 0 || p.y > canvas.height) p.vy *= -1;

            const dx = mouse.x - p.x;
            const dy = mouse.y - p.y;
            const dist = Math.sqrt(dx * dx + dy * dy);
            if (dist < MOUSE_DIST) {
                p.vx += dx * 0.0003;
                p.vy += dy * 0.0003;
            }

            p.vx *= 0.999;
            p.vy *= 0.999;
        });

        // Draw connections between particles
        for (let i = 0; i < particles.length; i++) {
            for (let j = i + 1; j < particles.length; j++) {
                const dx = particles[i].x - particles[j].x;
                const dy = particles[i].y - particles[j].y;
                const dist = Math.sqrt(dx * dx + dy * dy);
                if (dist < CONNECT_DIST) {
                    const alpha = (1 - dist / CONNECT_DIST) * 0.3;
                    ctx.beginPath();
                    ctx.moveTo(particles[i].x, particles[i].y);
                    ctx.lineTo(particles[j].x, particles[j].y);
                    ctx.strokeStyle = `rgba(16, 185, 129, ${alpha})`;
                    ctx.lineWidth = 0.5;
                    ctx.stroke();
                }
            }
        }

        // Draw mouse connections
        particles.forEach(p => {
            const dx = mouse.x - p.x;
            const dy = mouse.y - p.y;
            const dist = Math.sqrt(dx * dx + dy * dy);
            if (dist < MOUSE_DIST) {
                const alpha = (1 - dist / MOUSE_DIST) * 0.5;
                ctx.beginPath();
                ctx.moveTo(p.x, p.y);
                ctx.lineTo(mouse.x, mouse.y);
                ctx.strokeStyle = `rgba(52, 211, 153, ${alpha})`;
                ctx.lineWidth = 0.8;
                ctx.stroke();
            }
        });

        // Draw particles
        particles.forEach(p => {
            const dx = mouse.x - p.x;
            const dy = mouse.y - p.y;
            const dist = Math.sqrt(dx * dx + dy * dy);
            const glow = dist < MOUSE_DIST ? 1.5 : 1;

            ctx.beginPath();
            ctx.arc(p.x, p.y, p.r * glow, 0, Math.PI * 2);
            ctx.fillStyle = dist < MOUSE_DIST
                ? 'rgba(52, 211, 153, 0.9)'
                : 'rgba(16, 185, 129, 0.5)';
            ctx.fill();
        });

        requestAnimationFrame(animate);
    }
    animate();
})();

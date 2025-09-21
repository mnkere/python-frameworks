        // Part 2: JavaScript Functions
        
        // Global variable to demonstrate scope
        let globalCounter = 0;
        
        // Function with parameters and return value
        function calculateArea(width, height) {
            // Local variables - these are only accessible within this function
            const area = width * height;
            return area;
        }
        
        // Function that modifies a global variable
        function incrementCounter() {
            globalCounter++;
            return globalCounter;
        }
        
        // Function with default parameters
        function formatString(str, prefix = "Result: ", suffix = "!") {
            return prefix + str + suffix;
        }
        
        // Function that uses another function (demonstrating function reuse)
        function calculateAndFormatArea(width, height) {
            const area = calculateArea(width, height);
            return formatString(area, "The area is ", " square units");
        }
        
        // DOM manipulation functions
        document.getElementById('calculateBtn').addEventListener('click', function() {
            // Generate random values for demonstration
            const width = Math.floor(Math.random() * 20) + 5;
            const height = Math.floor(Math.random() * 20) + 5;
            
            // Call our function with parameters and get return value
            const result = calculateAndFormatArea(width, height);
            
            // Display the result
            document.getElementById('jsResult').innerHTML = 
                `${result}<br>Width: ${width}, Height: ${height}`;
        });
        
        document.getElementById('stringBtn').addEventListener('click', function() {
            const strings = ["Hello", "Web", "Animation", "JavaScript", "CSS"];
            const randomStr = strings[Math.floor(Math.random() * strings.length)];
            
            // Call function with different parameters
            const result = formatString(randomStr, ">>> ", " <<<");
            
            document.getElementById('jsResult').innerHTML = result;
        });
        
        document.getElementById('counterBtn').addEventListener('click', function() {
            // This function modifies the global variable
            const currentCount = incrementCounter();
            
            document.getElementById('jsResult').innerHTML = 
                `Counter has been clicked ${currentCount} times.<br>
                 The global counter variable is: ${globalCounter}`;
        });
        
        // Part 3: Combining CSS Animations with JavaScript
        
        // Animation control
        const animBox = document.getElementById('animBox');
        let animationInterval;
        
        document.getElementById('startAnim').addEventListener('click', function() {
            // Start animation by adding a CSS class
            animBox.classList.add('pulse');
            
            // Also change colors periodically with JavaScript
            const colors = ['#3498db', '#e74c3c', '#2ecc71', '#f39c12', '#9b59b6'];
            let colorIndex = 0;
            
            if (animationInterval) clearInterval(animationInterval);
            
            animationInterval = setInterval(() => {
                animBox.style.backgroundColor = colors[colorIndex];
                colorIndex = (colorIndex + 1) % colors.length;
            }, 1000);
        });
        
        document.getElementById('stopAnim').addEventListener('click', function() {
            // Stop animation by removing the CSS class
            animBox.classList.remove('pulse');
            
            // Stop the color changing interval
            clearInterval(animationInterval);
        });
        
        // Modal control
        const modal = document.getElementById('demoModal');
        
        document.getElementById('openModal').addEventListener('click', function() {
            // Show modal by adding CSS class
            modal.classList.add('active');
        });
        
        document.getElementById('closeModal').addEventListener('click', function() {
            // Hide modal by removing CSS class
            modal.classList.remove('active');
        });
        
        // Close modal if clicked outside content
        window.addEventListener('click', function(event) {
            if (event.target === modal) {
                modal.classList.remove('active');
            }
        });
        
        // Dynamic styling
        const colorBox = document.getElementById('colorBox');
        const colors = ['#3498db', '#e74c3c', '#2ecc71', '#f39c12', '#9b59b6'];
        const shapes = ['border-radius: 8px', 'border-radius: 50%', 'border-radius: 0', 'border-radius: 20px'];
        let colorIndex = 0;
        let shapeIndex = 0;
        
        document.getElementById('changeColor').addEventListener('click', function() {
            colorIndex = (colorIndex + 1) % colors.length;
            // Change color with transition
            colorBox.style.backgroundColor = colors[colorIndex];
        });
        
        document.getElementById('changeShape').addEventListener('click', function() {
            shapeIndex = (shapeIndex + 1) % shapes.length;
            // Change shape with transition
            colorBox.style = shapes[shapeIndex];
        });
        
        // Card flip with JavaScript
        const card = document.querySelector('.card');
        card.addEventListener('click', function() {
            // Toggle flip class to trigger CSS animation
            this.classList.toggle('flipped');
        });
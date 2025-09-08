import math
import random
import sys
import os
import neat
import pygame

# Constants
WIDTH = 1280
HEIGHT = 720
CAR_SIZE_X = 25
CAR_SIZE_Y = 12
BORDER_COLOR = (255, 255, 255, 255)  # White borders

current_generation = 0

class Car:
    def __init__(self):
        # Create a simple car sprite
        self.sprite = pygame.Surface((CAR_SIZE_X, CAR_SIZE_Y), pygame.SRCALPHA)
        pygame.draw.rect(self.sprite, (255, 0, 0), (0, 0, CAR_SIZE_X, CAR_SIZE_Y))
        pygame.draw.rect(self.sprite, (255, 255, 255), (2, 2, CAR_SIZE_X-4, CAR_SIZE_Y-4))
        
        self.rotated_sprite = self.sprite
        
        # Start cars in a safe position (center of track)
        self.position = [WIDTH // 2 - CAR_SIZE_X // 2, HEIGHT // 2 - CAR_SIZE_Y // 2]
        self.angle = random.uniform(0, 360)  # Random starting direction
        self.speed = 3
        self.speed_set = False
        
        # Calculate center
        self.center = [self.position[0] + CAR_SIZE_X / 2, self.position[1] + CAR_SIZE_Y / 2]
        
        # Sensors
        self.radars = []
        self.alive = True
        self.distance = 0
        self.time = 0
        
        # Car corners for collision detection
        self.corners = []

    def draw(self, screen):
        if self.alive:
            # Draw car with bright border for visibility
            pygame.draw.rect(screen, (255, 255, 0), 
                           (self.position[0]-2, self.position[1]-2, 
                            CAR_SIZE_X+4, CAR_SIZE_Y+4), 2)
            screen.blit(self.rotated_sprite, self.position)
            self.draw_radar(screen)

    def draw_radar(self, screen):
        if self.radars:
            for radar in self.radars:
                position = radar[0]
                pygame.draw.line(screen, (0, 255, 0), self.center, position, 2)
                pygame.draw.circle(screen, (0, 255, 0), position, 3)

    def check_collision(self, game_map):
        self.alive = True
        for point in self.corners:
            x, y = int(point[0]), int(point[1])
            if not (0 <= x < WIDTH and 0 <= y < HEIGHT):
                self.alive = False
                break
            try:
                if game_map.get_at((x, y)) == BORDER_COLOR:
                    self.alive = False
                    break
            except:
                self.alive = False
                break

    def check_radar(self, degree, game_map):
        length = 0
        angle_rad = math.radians(self.angle + degree)
        cos_angle = math.cos(angle_rad)
        sin_angle = math.sin(angle_rad)
        
        max_length = 80
        step_size = 2
        
        while length < max_length:
            length += step_size
            x = int(self.center[0] + cos_angle * length)
            y = int(self.center[1] + sin_angle * length)
            
            if not (0 <= x < WIDTH and 0 <= y < HEIGHT):
                break
                
            try:
                if game_map.get_at((x, y)) == BORDER_COLOR:
                    break
            except:
                break
        
        dist = int(math.sqrt((x - self.center[0])**2 + (y - self.center[1])**2))
        self.radars.append([(x, y), dist])

    def update(self, game_map):
        if not self.speed_set:
            self.speed = 3
            self.speed_set = True

        # Update position
        self.rotated_sprite = self.rotate_center(self.sprite, self.angle)
        
        # Move car
        self.position[0] += math.cos(math.radians(self.angle)) * self.speed
        self.position[1] += math.sin(math.radians(self.angle)) * self.speed
        
        # Keep car on screen
        self.position[0] = max(0, min(WIDTH - CAR_SIZE_X, self.position[0]))
        self.position[1] = max(0, min(HEIGHT - CAR_SIZE_Y, self.position[1]))
        
        # Update center
        self.center = [self.position[0] + CAR_SIZE_X / 2, self.position[1] + CAR_SIZE_Y / 2]
        
        # Calculate corners
        self.calculate_corners()
        
        # Update distance and time
        self.distance += self.speed
        self.time += 1
        
        # Check collision
        self.check_collision(game_map)
        
        # Clear and update radars
        self.radars.clear()
        if self.alive:
            for d in range(-90, 120, 45):
                self.check_radar(d, game_map)

    def calculate_corners(self):
        # Calculate car corners for collision detection
        length = 0.5 * CAR_SIZE_X
        width = 0.5 * CAR_SIZE_Y
        
        angle_rad = math.radians(self.angle)
        cos_angle = math.cos(angle_rad)
        sin_angle = math.sin(angle_rad)
        
        corners_local = [
            [-length, -width],   # top-left
            [length, -width],    # top-right
            [length, width],      # bottom-right
            [-length, width]      # bottom-left
        ]
        
        self.corners = []
        for corner in corners_local:
            x = self.center[0] + corner[0] * cos_angle - corner[1] * sin_angle
            y = self.center[1] + corner[0] * sin_angle + corner[1] * cos_angle
            self.corners.append([x, y])

    def get_data(self):
        # Return radar distances normalized
        return_values = [0, 0, 0, 0, 0]
        for i, radar in enumerate(self.radars):
            if i < 5:
                return_values[i] = int(radar[1] / 15)
        return return_values

    def is_alive(self):
        return self.alive

    def get_reward(self):
        # Reward based on distance traveled
        return self.distance / 50.0

    def rotate_center(self, image, angle):
        # Rotate image around center
        rotated_image = pygame.transform.rotate(image, -angle)
        return rotated_image

def create_simple_track():
    # Create a simple track with safe starting area
    track = pygame.Surface((WIDTH, HEIGHT))
    track.fill((0, 0, 0))  # Black background
    
    # Draw a simple oval track with thick borders
    pygame.draw.ellipse(track, (255, 255, 255), (300, 200, WIDTH-600, HEIGHT-400), 40)
    pygame.draw.ellipse(track, (0, 0, 0), (340, 240, WIDTH-680, HEIGHT-480))
    
    return track

def run_simulation(genomes, config):
    global current_generation
    
    # Initialize pygame
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(f"Self-Driving Car - Generation {current_generation}")
    
    # Create networks and cars
    nets = []
    cars = []
    
    for i, g in genomes:
        net = neat.nn.FeedForwardNetwork.create(g, config)
        nets.append(net)
        g.fitness = 0
        cars.append(Car())
    
    current_generation += 1
    print(f"Generation {current_generation}: Created {len(cars)} cars")
    
    # Always use simple track for reliability
    game_map = create_simple_track()
    print("Using simple track for reliable operation")
    
    # Fonts
    font = pygame.font.SysFont("Arial", 20)
    clock = pygame.time.Clock()
    
    # Main simulation loop
    counter = 0
    max_time = 20 * 60  # 20 seconds at 60 FPS
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit(0)
        
        # Update cars
        for i, car in enumerate(cars):
            if car.is_alive():
                # Get neural network output
                output = nets[i].activate(car.get_data())
                
                # Convert output to actions
                if len(output) >= 4:
                    if output[0] > 0.5:
                        car.angle += 2  # Turn left
                    if output[1] > 0.5:
                        car.angle -= 2  # Turn right
                    if output[2] > 0.5:
                        car.speed = max(1, car.speed - 0.3)  # Slow down
                    if output[3] > 0.5:
                        car.speed = min(8, car.speed + 0.3)  # Speed up
                
                # Update car
                car.update(game_map)
                
                # Update fitness
                genomes[i][1].fitness += car.get_reward()
        
        # Check if any cars are still alive
        alive_count = sum(1 for car in cars if car.is_alive())
        
        if alive_count == 0:
            print(f"All cars crashed in generation {current_generation}")
            break
        
        # Draw everything
        screen.blit(game_map, (0, 0))
        
        for car in cars:
            car.draw(screen)
        
        # Draw UI
        text = font.render(f"Generation: {current_generation}", True, (255, 255, 255))
        screen.blit(text, (10, 10))
        
        text = font.render(f"Alive: {alive_count}", True, (255, 255, 255))
        screen.blit(text, (10, 40))
        
        text = font.render(f"Time: {counter // 60}s", True, (255, 255, 255))
        screen.blit(text, (10, 70))
        
        pygame.display.flip()
        clock.tick(60)
        
        counter += 1
        if counter >= max_time:
            print(f"Time limit reached in generation {current_generation}")
            break

if __name__ == "__main__":
    # Load config
    config_path = "./config.txt"
    config = neat.config.Config(neat.DefaultGenome,
                                neat.DefaultReproduction,
                                neat.DefaultSpeciesSet,
                                neat.DefaultStagnation,
                                config_path)
    
    # Create population
    population = neat.Population(config)
    population.add_reporter(neat.StdOutReporter(True))
    stats = neat.StatisticsReporter()
    population.add_reporter(stats)
    
    # Run simulation
    print("Starting self-driving car simulation...")
    population.run(run_simulation, 30)


"""
Standalone GAN Example (Generator vs. Discriminator)
Focuses on:
- Generator: maps random noise z -> synthetic sample
- Discriminator: classifies real vs. generated samples
- Adversarial min-max training loop & mode-collapse awareness
"""

import torch
import torch.nn as nn


class Generator(nn.Module):
    """Maps a latent noise vector z into a data sample (e.g., flattened 28x28 = 784)."""

    def __init__(self, noise_dim: int = 32, hidden_dim: int = 128, output_dim: int = 784):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(noise_dim, hidden_dim),
            nn.LeakyReLU(0.2, inplace=True),
            nn.Linear(hidden_dim, hidden_dim * 2),
            nn.LeakyReLU(0.2, inplace=True),
            nn.Linear(hidden_dim * 2, output_dim),
            nn.Tanh(),  # Output scaled to [-1, 1]
        )

    def forward(self, z: torch.Tensor) -> torch.Tensor:
        return self.net(z)


class Discriminator(nn.Module):
    """Outputs a logit indicating whether an input sample is real or fake."""

    def __init__(self, input_dim: int = 784, hidden_dim: int = 128):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(input_dim, hidden_dim * 2),
            nn.LeakyReLU(0.2, inplace=True),
            nn.Linear(hidden_dim * 2, hidden_dim),
            nn.LeakyReLU(0.2, inplace=True),
            nn.Linear(hidden_dim, 1),  # Raw logit (paired with BCEWithLogitsLoss)
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x)


def train_gan_step(
    generator: nn.Module,
    discriminator: nn.Module,
    opt_g: torch.optim.Optimizer,
    opt_d: torch.optim.Optimizer,
    criterion: nn.Module,
    real_batch: torch.Tensor,
    noise_dim: int = 32,
) -> dict[str, float]:
    """Runs one paired training step for Discriminator and Generator."""
    batch_size = real_batch.size(0)
    device = real_batch.device

    real_labels = torch.ones(batch_size, 1, device=device)
    fake_labels = torch.zeros(batch_size, 1, device=device)

    # 1. Train Discriminator: maximize log(D(x)) + log(1 - D(G(z)))
    z = torch.randn(batch_size, noise_dim, device=device)
    with torch.no_grad():
        fake_batch = generator(z)

    opt_d.zero_grad()
    d_real_logits = discriminator(real_batch)
    d_fake_logits = discriminator(fake_batch)
    d_loss_real = criterion(d_real_logits, real_labels)
    d_loss_fake = criterion(d_fake_logits, fake_labels)
    d_loss = d_loss_real + d_loss_fake
    d_loss.backward()
    opt_d.step()

    # 2. Train Generator: fool the Discriminator (use real_labels as target for G(z))
    z_for_g = torch.randn(batch_size, noise_dim, device=device)
    opt_g.zero_grad()
    generated_batch = generator(z_for_g)
    g_logits_on_fake = discriminator(generated_batch)
    g_loss = criterion(g_logits_on_fake, real_labels)
    g_loss.backward()
    opt_g.step()

    return {
        "d_loss": d_loss.item(),
        "g_loss": g_loss.item(),
    }


def run_gan_demo():
    torch.manual_seed(42)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    noise_dim = 32
    input_dim = 784
    batch_size = 64

    generator = Generator(noise_dim=noise_dim, output_dim=input_dim).to(device)
    discriminator = Discriminator(input_dim=input_dim).to(device)
    criterion = nn.BCEWithLogitsLoss()

    opt_g = torch.optim.Adam(generator.parameters(), lr=2e-4, betas=(0.5, 0.999))
    opt_d = torch.optim.Adam(discriminator.parameters(), lr=2e-4, betas=(0.5, 0.999))

    # Synthetic placeholder data in [-1, 1] for standalone execution
    dummy_real_data = torch.tanh(torch.randn(batch_size, input_dim, device=device))

    print("--- Running Standalone GAN Demo ---")
    for step in range(1, 6):
        metrics = train_gan_step(
            generator=generator,
            discriminator=discriminator,
            opt_g=opt_g,
            opt_d=opt_d,
            criterion=criterion,
            real_batch=dummy_real_data,
            noise_dim=noise_dim,
        )
        print(f"Step {step} | D Loss: {metrics['d_loss']:.4f} | G Loss: {metrics['g_loss']:.4f}")

    # Generate new samples from random noise
    generator.eval()
    with torch.no_grad():
        sample_noise = torch.randn(4, noise_dim, device=device)
        samples = generator(sample_noise)
    print(f"Generated sample batch shape: {tuple(samples.shape)}")


if __name__ == "__main__":
    run_gan_demo()

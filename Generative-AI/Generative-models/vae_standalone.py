"""
Standalone VAE Example (Encoder -> Latent Space -> Decoder)
Focuses on:
- Encoder outputs mu and logvar for the latent distribution
- Reparameterization trick: z = mu + exp(0.5 * logvar) * eps
- Total loss = Reconstruction Loss + kl_weight * KL Divergence
"""

import torch
import torch.nn as nn
import torch.nn.functional as F


class VAE(nn.Module):
    """Variational Autoencoder with reparameterized latent sampling."""

    def __init__(self, input_dim: int = 784, hidden_dim: int = 256, latent_dim: int = 16):
        super().__init__()
        # Encoder: input -> hidden -> (mu, logvar)
        self.enc_hidden = nn.Sequential(
            nn.Linear(input_dim, hidden_dim),
            nn.ReLU(inplace=True),
        )
        self.fc_mu = nn.Linear(hidden_dim, latent_dim)
        self.fc_logvar = nn.Linear(hidden_dim, latent_dim)

        # Decoder: latent z -> hidden -> reconstructed input
        self.decoder = nn.Sequential(
            nn.Linear(latent_dim, hidden_dim),
            nn.ReLU(inplace=True),
            nn.Linear(hidden_dim, input_dim),
            nn.Sigmoid(),  # Output in [0, 1] for normalized inputs / BCE reconstruction
        )

    def encode(self, x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        h = self.enc_hidden(x)
        mu = self.fc_mu(h)
        logvar = self.fc_logvar(h)
        return mu, logvar

    @staticmethod
    def reparameterize(mu: torch.Tensor, logvar: torch.Tensor) -> torch.Tensor:
        """
        Samples z ~ q(z|x) while keeping gradients differentiable w.r.t. mu and logvar:
        z = mu + std * eps, where std = exp(0.5 * logvar) and eps ~ N(0, I).
        """
        std = torch.exp(0.5 * logvar)
        eps = torch.randn_like(std)
        return mu + std * eps

    def decode(self, z: torch.Tensor) -> torch.Tensor:
        return self.decoder(z)

    def forward(self, x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
        mu, logvar = self.encode(x)
        z = self.reparameterize(mu, logvar)
        recon_x = self.decode(z)
        return recon_x, mu, logvar


def vae_loss(
    recon_x: torch.Tensor,
    x: torch.Tensor,
    mu: torch.Tensor,
    logvar: torch.Tensor,
    kl_weight: float = 1.0,
) -> tuple[torch.Tensor, float, float]:
    """
    Computes total VAE loss:
    1. Reconstruction loss (MSE here; can be used as an anomaly score on unseen data)
    2. KL divergence between N(mu, sigma^2) and standard normal N(0, I)
    """
    recon_loss = F.mse_loss(recon_x, x, reduction="mean")
    # KL divergence averaged across batch elements
    kl_div = -0.5 * torch.mean(1.0 + logvar - mu.pow(2) - logvar.exp())
    total_loss = recon_loss + kl_weight * kl_div
    return total_loss, recon_loss.item(), kl_div.item()


def run_vae_demo():
    torch.manual_seed(42)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    input_dim = 784
    latent_dim = 16
    batch_size = 64

    model = VAE(input_dim=input_dim, hidden_dim=256, latent_dim=latent_dim).to(device)
    optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)

    # Synthetic placeholder data in [0, 1] for standalone execution
    dummy_data = torch.rand(batch_size, input_dim, device=device)

    print("--- Running Standalone VAE Demo ---")
    model.train()
    for step in range(1, 6):
        optimizer.zero_grad()
        recon_x, mu, logvar = model(dummy_data)
        loss, recon_val, kl_val = vae_loss(recon_x, dummy_data, mu, logvar, kl_weight=1.0)
        loss.backward()
        optimizer.step()
        print(
            f"Step {step} | Total Loss: {loss.item():.4f} "
            f"| Recon Loss: {recon_val:.4f} | KL Div: {kl_val:.4f}"
        )

    # Generate new samples directly from standard normal prior z ~ N(0, I)
    model.eval()
    with torch.no_grad():
        prior_z = torch.randn(4, latent_dim, device=device)
        generated_from_prior = model.decode(prior_z)
    print(f"Samples decoded from latent prior shape: {tuple(generated_from_prior.shape)}")


if __name__ == "__main__":
    run_vae_demo()
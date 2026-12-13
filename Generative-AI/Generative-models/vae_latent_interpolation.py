"""
Standalone VAE Example with Latent Space Linear Interpolation
Extends the base VAE with:
- Encoder -> (mu, logvar) -> Reparameterization trick -> Decoder
- Reconstruction + KL divergence training loop
- Linear interpolation between two latent vectors z1 and z2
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
            nn.Sigmoid(),  # Output scaled to [0, 1]
        )

    def encode(self, x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        h = self.enc_hidden(x)
        mu = self.fc_mu(h)
        logvar = self.fc_logvar(h)
        return mu, logvar

    @staticmethod
    def reparameterize(mu: torch.Tensor, logvar: torch.Tensor) -> torch.Tensor:
        """
        Reparameterization trick:
        z = mu + exp(0.5 * logvar) * eps, where eps ~ N(0, I).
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
    """Computes total VAE loss = reconstruction loss + kl_weight * KL divergence."""
    recon_loss = F.mse_loss(recon_x, x, reduction="mean")
    kl_div = -0.5 * torch.mean(1.0 + logvar - mu.pow(2) - logvar.exp())
    total_loss = recon_loss + kl_weight * kl_div
    return total_loss, recon_loss.item(), kl_div.item()


@torch.no_grad()
def interpolate_latents(
    model: VAE,
    z1: torch.Tensor,
    z2: torch.Tensor,
    steps: int = 7,
) -> tuple[torch.Tensor, torch.Tensor]:
    """
    Linearly interpolates between two latent vectors z1 and z2 across `steps`
    evenly spaced mixing weights alpha in [0.0, 1.0]:
        z(alpha) = (1 - alpha) * z1 + alpha * z2

    Returns:
        interp_z: Tensor of shape (steps, latent_dim)
        decoded_x: Tensor of shape (steps, input_dim)
    """
    model.eval()
    z1_vec = z1.squeeze(0) if z1.ndim > 1 else z1
    z2_vec = z2.squeeze(0) if z2.ndim > 1 else z2

    alphas = torch.linspace(0.0, 1.0, steps=steps, device=z1_vec.device).unsqueeze(1)
    interp_z = (1.0 - alphas) * z1_vec.unsqueeze(0) + alphas * z2_vec.unsqueeze(0)
    decoded_x = model.decode(interp_z)
    return interp_z, decoded_x


@torch.no_grad()
def interpolate_between_inputs(
    model: VAE,
    x1: torch.Tensor,
    x2: torch.Tensor,
    steps: int = 7,
    use_mean: bool = True,
) -> tuple[torch.Tensor, torch.Tensor]:
    """
    Encodes two input samples x1 and x2 into latent vectors z1 and z2, then
    interpolates smoothly between them through the decoder.

    If `use_mean=True`, uses deterministic posterior means (mu1, mu2) for clean
    transitions; otherwise samples via reparameterization.
    """
    model.eval()
    mu1, logvar1 = model.encode(x1.unsqueeze(0) if x1.ndim == 1 else x1)
    mu2, logvar2 = model.encode(x2.unsqueeze(0) if x2.ndim == 1 else x2)

    if use_mean:
        z1 = mu1[0]
        z2 = mu2[0]
    else:
        z1 = model.reparameterize(mu1, logvar1)[0]
        z2 = model.reparameterize(mu2, logvar2)[0]

    return interpolate_latents(model, z1, z2, steps=steps)


def run_vae_interpolation_demo():
    torch.manual_seed(42)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    input_dim = 784
    latent_dim = 16
    batch_size = 64

    model = VAE(input_dim=input_dim, hidden_dim=256, latent_dim=latent_dim).to(device)
    optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)

    # Synthetic training data in [0, 1]
    dummy_data = torch.rand(batch_size, input_dim, device=device)

    print("--- 1. Training VAE ---")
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

    # 2. Direct interpolation between two latent vectors z1 and z2
    print("\n--- 2. Direct Latent Interpolation (z1 -> z2) ---")
    z1 = torch.randn(latent_dim, device=device)
    z2 = torch.randn(latent_dim, device=device)
    interp_z, decoded_from_z = interpolate_latents(model, z1, z2, steps=5)
    print(f"Interpolated latent shape: {tuple(interp_z.shape)}")
    print(f"Decoded outputs shape:     {tuple(decoded_from_z.shape)}")

    # 3. Interpolation between two encoded input samples x1 and x2
    print("\n--- 3. Input-to-Input Latent Interpolation (x1 -> x2) ---")
    x1 = dummy_data[0]
    x2 = dummy_data[1]
    _, decoded_from_inputs = interpolate_between_inputs(model, x1, x2, steps=5, use_mean=True)
    print(f"Decoded transitions shape: {tuple(decoded_from_inputs.shape)}")

    # Verify adjacent step smoothness in output space
    for i in range(decoded_from_inputs.size(0) - 1):
        step_diff = F.mse_loss(decoded_from_inputs[i], decoded_from_inputs[i + 1]).item()
        print(f"  Transition step {i} -> {i + 1} MSE: {step_diff:.6f}")


if __name__ == "__main__":
    run_vae_interpolation_demo()
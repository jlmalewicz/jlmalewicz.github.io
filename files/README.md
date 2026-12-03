# test
### Papers: 
- [*A correlation between the ionization state of the inner accretion disk and the Eddington ratio of active galactic nuclei*](https://ui.adsabs.harvard.edu/abs/2011ApJ...734..112B/abstract). Ballantyne, McDuffie & Rusin, 2011.
- [*Revealing the accretion disk corona in Mrk 335 with multi-epoch X-ray spectroscopy*](https://ui.adsabs.harvard.edu/abs/2016MNRAS.456.2722K/abstract). Keek & Ballantyne, 2016.

### Summary: 

[Ballantyne, McDuffie & Rusin (BDR11, 2011)](https://ui.adsabs.harvard.edu/abs/2011ApJ...734..112B/abstract) and [Keek & Ballantyne (KB16, 2016)](https://ui.adsabs.harvard.edu/abs/2016MNRAS.456.2722K/abstract) investigate empirical correlations between the accretion disk **ionization** parameter ($\eta=4\pi F_X/n_H$) and accretion rate (as parametrized by the **Eddington ratio** $\lambda=L_{\rm bol}/L_{\rm Edd}$).

BDR11 picks out 10 AGN with well-constrained $M$ and $\xi$ from `reflionx` (Ross & Fabian 2002) reflection fits from the literature ($0.01\lesssim \lambda \lesssim 2$). 
KB16 instead focuses on Mrk 335, performing multi-epoch spectral analysis of all XMM-Newton, Suzaku, and NuSTAR observations of Seyfert 1 Mrk 335, which span almost 2 decades in dimensionless accretion rates ($-1.7\lesssim \log_{10} \lambda \lesssim -0.2$). They perform fits using `relxill` v0.2.

In both cases, they find an almost linear correlation between $\lambda$ and $\xi$, which they then compare to $\alpha$-disk predictions of $\sim \xi \propto \lambda^3$. 

Mrk 335’s X-ray spectrum features a **soft-excess**, which the authors note is likely made up of 2 components (which respond differently to changes in the accretion rate): one tied to reflection and thus dependent on the disk’s ionization state, and the other has a strength proportional to the overall flux.
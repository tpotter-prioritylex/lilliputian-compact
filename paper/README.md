# The paper

- `Lilliputian_Compact_R14.pdf`: final version, 37 pages.
- `Lilliputian_Compact_R14.docx`: the same, as a Word file.
- `Lilliputian_Compact_R14.md`: the source both are built from (pandoc Markdown).
- `figures/`: every image the paper uses. Figures 1 and 2 (`fig1.png`, `fig2.png`) are diagrams with no script. The rest are drawn by `../figures-src/` and `../study2-model/fig_side.py`.
- `build/`: `build.sh` and the helpers it calls (Word styles adapted from Apart Research's paper template, table and caption styling, page numbers, font embedding, and the Old Standard TT font).

Image files and the paper's figure numbers:

| File | In the paper |
|---|---|
| `fig1.png` | Figure 1 |
| `table2_buyer_types.png` | Table 1 (buyer types), also Appendix L |
| `table3_consumer_halt.png` | Table 2 (consumers), also Appendix L |
| `fig2.png` | Figure 2 |
| `fig5_two_panel.png` | Figure 3 (Study 2) |
| `fig4_over_time_v2.png` | Figure L1 (Appendix L) |

Build: `bash build/build.sh` (replaces the files here) or `bash build/build.sh some/folder` (writes there instead). Needs pandoc, python3 and LibreOffice.

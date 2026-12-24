## parse benchmark: c2-dense-dquo

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-c2-dense-dquo-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-c2-dense-dquo-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: c2-dense-dquo

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-c2-dense-dquo-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-c2-dense-dquo-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-c2-dense-dquo: MB/s](./ryml-bm-parse-c2-dense-dquo-all-mega_bytes_per_second.png)](./ryml-bm-parse-c2-dense-dquo-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-c2-dense-dquo: CPU time](./ryml-bm-parse-c2-dense-dquo-all-cpu_time_ms.png)](./ryml-bm-parse-c2-dense-dquo-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                parse benchmark: c2-dense-dquo                                               |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  695.23 |  38.57x | 3757.32% |          0.96 |       0.03x |     -97.41% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  365.79 |  20.29x | 1929.49% |          1.83 |       0.05x |     -95.07% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  698.98 |  38.78x | 3778.13% |          0.96 |       0.03x |     -97.42% |
| ryml_yaml_ievt_resize_inplace_reuse              |  699.90 |  38.83x | 3783.26% |          0.96 |       0.03x |     -97.42% |
| ryml_yaml_ievt_resize_inplace_reserve            |  703.15 |  39.01x | 3801.29% |          0.95 |       0.03x |     -97.44% |
| ryml_yaml_ievt_resize_inplace                    |  366.29 |  20.32x | 1932.29% |          1.83 |       0.05x |     -95.08% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  644.81 |  35.78x | 3477.62% |          1.04 |       0.03x |     -97.20% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  216.19 |  12.00x | 1099.51% |          3.10 |       0.08x |     -91.66% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  645.15 |  35.80x | 3479.51% |          1.04 |       0.03x |     -97.21% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  639.88 |  35.50x | 3450.27% |          1.05 |       0.03x |     -97.18% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  641.19 |  35.58x | 3457.51% |          1.05 |       0.03x |     -97.19% |
| ryml_yaml_ievt_noresize_inplace                  |  323.35 |  17.94x | 1694.06% |          2.07 |       0.06x |     -94.43% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  615.01 |  34.12x | 3312.28% |          1.09 |       0.03x |     -97.07% |
| ryml_yaml_tree_inplace_nofilter                  |  613.20 |  34.02x | 3302.24% |          1.09 |       0.03x |     -97.06% |
| ryml_yaml_tree_inplace_reuse_reserve             |  614.85 |  34.11x | 3311.38% |          1.09 |       0.03x |     -97.07% |
| ryml_yaml_tree_inplace_reuse                     |  612.50 |  33.98x | 3298.34% |          1.10 |       0.03x |     -97.06% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  616.04 |  34.18x | 3318.00% |          1.09 |       0.03x |     -97.07% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  615.41 |  34.15x | 3314.51% |          1.09 |       0.03x |     -97.07% |
| ryml_yaml_tree_inplace_reserve                   |  617.59 |  34.27x | 3326.56% |          1.09 |       0.03x |     -97.08% |
| ryml_yaml_tree_inplace                           |  612.72 |  34.00x | 3299.54% |          1.09 |       0.03x |     -97.06% |
| ryml_yaml_tree_arena_nofilter_reserve            |  593.85 |  32.95x | 3194.84% |          1.13 |       0.03x |     -96.96% |
| ryml_yaml_tree_arena_nofilter                    |  591.80 |  32.83x | 3183.49% |          1.13 |       0.03x |     -96.95% |
| ryml_yaml_tree_arena_reuse_reserve               |  591.54 |  32.82x | 3182.04% |          1.13 |       0.03x |     -96.95% |
| ryml_yaml_tree_arena_reuse                       |  585.26 |  32.47x | 3147.20% |          1.15 |       0.03x |     -96.92% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  588.03 |  32.63x | 3162.56% |          1.14 |       0.03x |     -96.93% |
| ryml_yaml_tree_arena_reuse_nofilter              |  569.68 |  31.61x | 3060.74% |          1.18 |       0.03x |     -96.84% |
| ryml_yaml_tree_arena_reserve                     |  583.78 |  32.39x | 3139.00% |          1.15 |       0.03x |     -96.91% |
| ryml_yaml_tree_arena                             |  584.31 |  32.42x | 3141.94% |          1.15 |       0.03x |     -96.92% |
| libyaml_arena                                    |  126.84 |   7.04x |  603.75% |          5.29 |       0.14x |     -85.79% |
| libyaml_arena_reuse                              |  130.28 |   7.23x |  622.81% |          5.15 |       0.14x |     -86.17% |
| libfyaml_arena                                   |    0.91 |   0.05x |  -94.95% |        737.73 |      19.82x |    1881.93% |
| yamlcpp_arena                                    |   18.02 |   1.00x |    0.00% |         37.22 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```


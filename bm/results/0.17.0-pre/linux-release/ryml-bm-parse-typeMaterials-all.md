## parse benchmark: typeMaterials

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-typeMaterials-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-typeMaterials-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: typeMaterials

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-typeMaterials-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-typeMaterials-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-typeMaterials: MB/s](./ryml-bm-parse-typeMaterials-all-mega_bytes_per_second.png)](./ryml-bm-parse-typeMaterials-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-typeMaterials: CPU time](./ryml-bm-parse-typeMaterials-all-cpu_time_ms.png)](./ryml-bm-parse-typeMaterials-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                parse benchmark: typeMaterials                                               |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  177.93 |  31.31x | 3030.56% |         11.25 |       0.03x |     -96.81% |
| ryml_yaml_ievt_resize_inplace_nofilter           |   92.69 |  16.31x | 1530.90% |         21.59 |       0.06x |     -93.87% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  174.56 |  30.71x | 2971.42% |         11.47 |       0.03x |     -96.74% |
| ryml_yaml_ievt_resize_inplace_reuse              |  175.61 |  30.90x | 2989.84% |         11.40 |       0.03x |     -96.76% |
| ryml_yaml_ievt_resize_inplace_reserve            |  173.15 |  30.47x | 2946.59% |         11.56 |       0.03x |     -96.72% |
| ryml_yaml_ievt_resize_inplace                    |   92.75 |  16.32x | 1531.93% |         21.58 |       0.06x |     -93.87% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  185.93 |  32.71x | 3171.40% |         10.77 |       0.03x |     -96.94% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   63.47 |  11.17x | 1016.72% |         31.54 |       0.09x |     -91.05% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  185.71 |  32.68x | 3167.58% |         10.78 |       0.03x |     -96.94% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  185.62 |  32.66x | 3165.97% |         10.78 |       0.03x |     -96.94% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  185.85 |  32.70x | 3170.00% |         10.77 |       0.03x |     -96.94% |
| ryml_yaml_ievt_noresize_inplace                  |   94.06 |  16.55x | 1555.04% |         21.28 |       0.06x |     -93.96% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  164.30 |  28.91x | 2790.84% |         12.18 |       0.03x |     -96.54% |
| ryml_yaml_tree_inplace_nofilter                  |  164.72 |  28.98x | 2798.16% |         12.15 |       0.03x |     -96.55% |
| ryml_yaml_tree_inplace_reuse_reserve             |  164.22 |  28.89x | 2789.46% |         12.19 |       0.03x |     -96.54% |
| ryml_yaml_tree_inplace_reuse                     |  164.36 |  28.92x | 2791.90% |         12.18 |       0.03x |     -96.54% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  163.45 |  28.76x | 2775.83% |         12.25 |       0.03x |     -96.52% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  163.18 |  28.71x | 2771.15% |         12.27 |       0.03x |     -96.52% |
| ryml_yaml_tree_inplace_reserve                   |  163.85 |  28.83x | 2782.94% |         12.22 |       0.03x |     -96.53% |
| ryml_yaml_tree_inplace                           |  163.42 |  28.75x | 2775.27% |         12.25 |       0.03x |     -96.52% |
| ryml_yaml_tree_arena_nofilter_reserve            |  161.87 |  28.48x | 2747.98% |         12.37 |       0.04x |     -96.49% |
| ryml_yaml_tree_arena_nofilter                    |  161.90 |  28.49x | 2748.63% |         12.36 |       0.04x |     -96.49% |
| ryml_yaml_tree_arena_reuse_reserve               |  162.11 |  28.52x | 2752.27% |         12.35 |       0.04x |     -96.49% |
| ryml_yaml_tree_arena_reuse                       |  162.23 |  28.54x | 2754.38% |         12.34 |       0.04x |     -96.50% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  161.05 |  28.34x | 2733.56% |         12.43 |       0.04x |     -96.47% |
| ryml_yaml_tree_arena_reuse_nofilter              |  161.15 |  28.35x | 2735.47% |         12.42 |       0.04x |     -96.47% |
| ryml_yaml_tree_arena_reserve                     |  161.72 |  28.45x | 2745.39% |         12.38 |       0.04x |     -96.49% |
| ryml_yaml_tree_arena                             |  160.87 |  28.30x | 2730.46% |         12.44 |       0.04x |     -96.47% |
| libyaml_arena                                    |   40.04 |   7.04x |  604.42% |         49.99 |       0.14x |     -85.80% |
| libyaml_arena_reuse                              |   50.92 |   8.96x |  796.00% |         39.30 |       0.11x |     -88.84% |
| libfyaml_arena                                   |    0.61 |   0.11x |  -89.23% |       3271.39 |       9.29x |     828.93% |
| yamlcpp_arena                                    |    5.68 |   1.00x |    0.00% |        352.17 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```


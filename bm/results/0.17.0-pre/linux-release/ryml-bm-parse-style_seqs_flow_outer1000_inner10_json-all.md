## parse benchmark: style_seqs_flow_outer1000_inner10_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_seqs_flow_outer1000_inner10_json-ryml_tree_estimate'>ryml_tree_estimate</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_seqs_flow_outer1000_inner10_json-ryml_tree_estimate"/>

### parse benchmark: style_seqs_flow_outer1000_inner10_json

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner10_json-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner10_json-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner10_json: MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner10_json-all-mega_bytes_per_second.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner10_json-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner10_json: CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner10_json-all-cpu_time_ms.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner10_json-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------------------------+
|                                    parse benchmark: style_seqs_flow_outer1000_inner10_json                                     |
+--------------------------------------------------+---------+----------+------------+---------------+-------------+-------------+
| function                                         |    MB/s |  MB/s(x) |    MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+----------+------------+---------------+-------------+-------------+
| ryml_tree_estimate                               | 5391.55 | 1433.62x | 143262.01% |          0.01 |       0.00x |     -99.93% |
| ryml_ievt_estimate                               |  738.41 |  196.34x |  19534.30% |          0.06 |       0.01x |     -99.49% |
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  128.98 |   34.30x |   3329.50% |          0.33 |       0.03x |     -97.08% |
| ryml_yaml_ievt_resize_inplace_nofilter           |   70.86 |   18.84x |   1784.12% |          0.61 |       0.05x |     -94.69% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  128.47 |   34.16x |   3316.05% |          0.33 |       0.03x |     -97.07% |
| ryml_yaml_ievt_resize_inplace_reuse              |  129.12 |   34.33x |   3333.24% |          0.33 |       0.03x |     -97.09% |
| ryml_yaml_ievt_resize_inplace_reserve            |  129.26 |   34.37x |   3337.10% |          0.33 |       0.03x |     -97.09% |
| ryml_yaml_ievt_resize_inplace                    |   70.83 |   18.83x |   1783.27% |          0.61 |       0.05x |     -94.69% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  144.72 |   38.48x |   3748.16% |          0.30 |       0.03x |     -97.40% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   48.58 |   12.92x |   1191.76% |          0.88 |       0.08x |     -92.26% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  144.35 |   38.38x |   3738.27% |          0.30 |       0.03x |     -97.39% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  144.52 |   38.43x |   3742.91% |          0.30 |       0.03x |     -97.40% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  144.47 |   38.42x |   3741.54% |          0.30 |       0.03x |     -97.40% |
| ryml_yaml_ievt_noresize_inplace                  |   72.93 |   19.39x |   1839.23% |          0.59 |       0.05x |     -94.84% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  114.90 |   30.55x |   2955.27% |          0.37 |       0.03x |     -96.73% |
| ryml_yaml_tree_inplace_nofilter                  |   84.09 |   22.36x |   2135.91% |          0.51 |       0.04x |     -95.53% |
| ryml_yaml_tree_inplace_reuse_reserve             |  115.42 |   30.69x |   2969.03% |          0.37 |       0.03x |     -96.74% |
| ryml_yaml_tree_inplace_reuse                     |  115.15 |   30.62x |   2961.95% |          0.37 |       0.03x |     -96.73% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  114.58 |   30.47x |   2946.66% |          0.37 |       0.03x |     -96.72% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  105.01 |   27.92x |   2692.13% |          0.41 |       0.04x |     -96.42% |
| ryml_yaml_tree_inplace_reserve                   |  112.96 |   30.04x |   2903.69% |          0.38 |       0.03x |     -96.67% |
| ryml_yaml_tree_inplace                           |   83.16 |   22.11x |   2111.34% |          0.52 |       0.05x |     -95.48% |
| ryml_yaml_tree_arena_nofilter_reserve            |  114.00 |   30.31x |   2931.28% |          0.38 |       0.03x |     -96.70% |
| ryml_yaml_tree_arena_nofilter                    |   78.06 |   20.76x |   1975.54% |          0.55 |       0.05x |     -95.18% |
| ryml_yaml_tree_arena_reuse_reserve               |  111.67 |   29.69x |   2869.44% |          0.38 |       0.03x |     -96.63% |
| ryml_yaml_tree_arena_reuse                       |  111.18 |   29.56x |   2856.24% |          0.39 |       0.03x |     -96.62% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  110.89 |   29.49x |   2848.55% |          0.39 |       0.03x |     -96.61% |
| ryml_yaml_tree_arena_reuse_nofilter              |   81.54 |   21.68x |   2068.23% |          0.53 |       0.05x |     -95.39% |
| ryml_yaml_tree_arena_reserve                     |  111.68 |   29.70x |   2869.69% |          0.38 |       0.03x |     -96.63% |
| ryml_yaml_tree_arena                             |   81.95 |   21.79x |   2078.95% |          0.52 |       0.05x |     -95.41% |
| ryml_json_ievt_resize_inplace_nofilter_reserve   |  165.38 |   43.97x |   4297.35% |          0.26 |       0.02x |     -97.73% |
| ryml_json_ievt_resize_inplace_nofilter           |  105.03 |   27.93x |   2692.79% |          0.41 |       0.04x |     -96.42% |
| ryml_json_ievt_resize_inplace_reuse_nofilter     |  182.39 |   48.50x |   4749.66% |          0.24 |       0.02x |     -97.94% |
| ryml_json_ievt_resize_inplace_reuse              |  181.65 |   48.30x |   4730.01% |          0.24 |       0.02x |     -97.93% |
| ryml_json_ievt_resize_inplace_reserve            |  165.75 |   44.07x |   4307.23% |          0.26 |       0.02x |     -97.73% |
| ryml_json_ievt_resize_inplace                    |  104.10 |   27.68x |   2668.04% |          0.41 |       0.04x |     -96.39% |
| ryml_json_ievt_noresize_inplace_nofilter_reserve |  203.65 |   54.15x |   5315.16% |          0.21 |       0.02x |     -98.15% |
| ryml_json_ievt_noresize_inplace_nofilter         |  106.90 |   28.43x |   2742.51% |          0.40 |       0.04x |     -96.48% |
| ryml_json_ievt_noresize_inplace_reuse_nofilter   |  205.98 |   54.77x |   5376.90% |          0.21 |       0.02x |     -98.17% |
| ryml_json_ievt_noresize_inplace_reuse            |  205.88 |   54.74x |   5374.26% |          0.21 |       0.02x |     -98.17% |
| ryml_json_ievt_noresize_inplace_reserve          |  206.59 |   54.93x |   5393.31% |          0.21 |       0.02x |     -98.18% |
| ryml_json_ievt_noresize_inplace                  |  107.68 |   28.63x |   2763.29% |          0.40 |       0.03x |     -96.51% |
| ryml_json_tree_inplace_nofilter_reserve          |  156.89 |   41.72x |   4071.72% |          0.27 |       0.02x |     -97.60% |
| ryml_json_tree_inplace_nofilter                  |  104.05 |   27.67x |   2666.58% |          0.41 |       0.04x |     -96.39% |
| ryml_json_tree_inplace_reuse_reserve             |  158.84 |   42.24x |   4123.57% |          0.27 |       0.02x |     -97.63% |
| ryml_json_tree_inplace_reuse                     |  157.85 |   41.97x |   4097.29% |          0.27 |       0.02x |     -97.62% |
| ryml_json_tree_inplace_reuse_nofilter_reserve    |  157.59 |   41.90x |   4090.41% |          0.27 |       0.02x |     -97.61% |
| ryml_json_tree_inplace_reuse_nofilter            |  157.13 |   41.78x |   4078.12% |          0.27 |       0.02x |     -97.61% |
| ryml_json_tree_inplace_reserve                   |  157.50 |   41.88x |   4087.95% |          0.27 |       0.02x |     -97.61% |
| ryml_json_tree_inplace                           |  105.00 |   27.92x |   2692.07% |          0.41 |       0.04x |     -96.42% |
| ryml_json_tree_arena_nofilter_reserve            |  155.95 |   41.47x |   4046.77% |          0.28 |       0.02x |     -97.59% |
| ryml_json_tree_arena_nofilter                    |  103.67 |   27.57x |   2656.69% |          0.41 |       0.04x |     -96.37% |
| ryml_json_tree_arena_reuse_reserve               |  154.97 |   41.21x |   4020.75% |          0.28 |       0.02x |     -97.57% |
| ryml_json_tree_arena_reuse                       |  154.68 |   41.13x |   4012.92% |          0.28 |       0.02x |     -97.57% |
| ryml_json_tree_arena_reuse_nofilter_reserve      |  154.09 |   40.97x |   3997.28% |          0.28 |       0.02x |     -97.56% |
| ryml_json_tree_arena_reuse_nofilter              |  154.35 |   41.04x |   4004.28% |          0.28 |       0.02x |     -97.56% |
| ryml_json_tree_arena_reserve                     |  154.93 |   41.20x |   4019.71% |          0.28 |       0.02x |     -97.57% |
| ryml_json_tree_arena                             |  103.64 |   27.56x |   2655.85% |          0.41 |       0.04x |     -96.37% |
| libyaml_arena                                    |   26.64 |    7.08x |    608.35% |          1.61 |       0.14x |     -85.88% |
| libyaml_arena_reuse                              |   29.46 |    7.83x |    683.42% |          1.46 |       0.13x |     -87.24% |
| libfyaml_arena                                   |   16.05 |    4.27x |    326.78% |          2.67 |       0.23x |     -76.57% |
| yamlcpp_arena                                    |    3.76 |    1.00x |      0.00% |         11.41 |       1.00x |       0.00% |
| rapidjson_arena                                  |  342.11 |   90.97x |   8996.63% |          0.13 |       0.01x |     -98.90% |
| rapidjson_inplace                                |  381.23 |  101.37x |  10036.95% |          0.11 |       0.01x |     -99.01% |
| sajson_arena                                     |  220.10 |   58.52x |   5752.44% |          0.19 |       0.02x |     -98.29% |
| sajson_inplace                                   |  217.46 |   57.82x |   5682.41% |          0.20 |       0.02x |     -98.27% |
| jsoncpp_arena                                    |   35.42 |    9.42x |    841.72% |          1.21 |       0.11x |     -89.38% |
| nlohmann_arena                                   |   57.93 |   15.40x |   1440.34% |          0.74 |       0.06x |     -93.51% |
+--------------------------------------------------+---------+----------+------------+---------------+-------------+-------------+
```


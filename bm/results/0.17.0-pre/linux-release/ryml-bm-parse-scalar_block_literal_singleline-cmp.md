## parse benchmark: scalar_block_literal_singleline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-scalar_block_literal_singleline-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-scalar_block_literal_singleline-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: scalar_block_literal_singleline

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-scalar_block_literal_singleline-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-scalar_block_literal_singleline-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_block_literal_singleline: MB/s](./ryml-bm-parse-scalar_block_literal_singleline-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-scalar_block_literal_singleline-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_block_literal_singleline: CPU time](./ryml-bm-parse-scalar_block_literal_singleline-cmp-cpu_time_ms.png)](./ryml-bm-parse-scalar_block_literal_singleline-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                        parse benchmark: scalar_block_literal_singleline                        |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  320.74 |  18.18x | 1717.61% |          0.02 |       0.06x |     -94.50% |
| ryml.ievt_noresize  |  328.67 |  18.63x | 1762.55% |          0.02 |       0.05x |     -94.63% |
| ryml.tree           |  302.96 |  17.17x | 1616.86% |          0.02 |       0.06x |     -94.18% |
| libyaml_arena       |  104.70 |   5.93x |  493.33% |          0.05 |       0.17x |     -83.15% |
| libyaml_arena_reuse |  104.11 |   5.90x |  490.00% |          0.05 |       0.17x |     -83.05% |
| libfyaml_arena      |   69.07 |   3.91x |  291.43% |          0.08 |       0.26x |     -74.45% |
| yamlcpp_arena       |   17.65 |   1.00x |    0.00% |          0.30 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```


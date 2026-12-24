## parse benchmark: scalar_block_folded_multiline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-scalar_block_folded_multiline-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-scalar_block_folded_multiline-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: scalar_block_folded_multiline

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-scalar_block_folded_multiline-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-scalar_block_folded_multiline-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_block_folded_multiline: MB/s](./ryml-bm-parse-scalar_block_folded_multiline-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-scalar_block_folded_multiline-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_block_folded_multiline: CPU time](./ryml-bm-parse-scalar_block_folded_multiline-cmp-cpu_time_ms.png)](./ryml-bm-parse-scalar_block_folded_multiline-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                         parse benchmark: scalar_block_folded_multiline                         |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  574.90 |  18.49x | 1749.18% |          0.13 |       0.05x |     -94.59% |
| ryml.ievt_noresize  |  577.84 |  18.59x | 1758.63% |          0.13 |       0.05x |     -94.62% |
| ryml.tree           |  575.21 |  18.50x | 1750.20% |          0.13 |       0.05x |     -94.60% |
| libyaml_arena       |  171.69 |   5.52x |  452.25% |          0.42 |       0.18x |     -81.89% |
| libyaml_arena_reuse |  171.46 |   5.52x |  451.51% |          0.42 |       0.18x |     -81.87% |
| libfyaml_arena      |  186.01 |   5.98x |  498.30% |          0.39 |       0.17x |     -83.29% |
| yamlcpp_arena       |   31.09 |   1.00x |    0.00% |          2.33 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```


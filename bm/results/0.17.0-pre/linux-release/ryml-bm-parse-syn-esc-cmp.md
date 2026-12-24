## parse benchmark: syn-esc

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-syn-esc-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-syn-esc-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: syn-esc

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-syn-esc-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-syn-esc-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-syn-esc: MB/s](./ryml-bm-parse-syn-esc-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-syn-esc-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-syn-esc: CPU time](./ryml-bm-parse-syn-esc-cmp-cpu_time_ms.png)](./ryml-bm-parse-syn-esc-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                    parse benchmark: syn-esc                                    |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  226.39 |  18.57x | 1756.69% |          4.24 |       0.05x |     -94.61% |
| ryml.ievt_noresize  |  230.58 |  18.91x | 1791.07% |          4.16 |       0.05x |     -94.71% |
| ryml.tree           |  229.69 |  18.84x | 1783.74% |          4.17 |       0.05x |     -94.69% |
| libyaml_arena       |   80.97 |   6.64x |  564.04% |         11.84 |       0.15x |     -84.94% |
| libyaml_arena_reuse |   83.50 |   6.85x |  584.82% |         11.48 |       0.15x |     -85.40% |
| libfyaml_arena      |    0.12 |   0.01x |  -99.03% |       8110.40 |     103.13x |   10213.08% |
| yamlcpp_arena       |   12.19 |   1.00x |    0.00% |         78.64 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```


## parse benchmark: typeIDs

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-typeIDs-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-typeIDs-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: typeIDs

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-typeIDs-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-typeIDs-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-typeIDs: MB/s](./ryml-bm-parse-typeIDs-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-typeIDs-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-typeIDs: CPU time](./ryml-bm-parse-typeIDs-cmp-cpu_time_ms.png)](./ryml-bm-parse-typeIDs-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                    parse benchmark: typeIDs                                    |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  258.81 |  19.00x | 1799.81% |        306.62 |       0.05x |     -94.74% |
| ryml.ievt_noresize  |  264.48 |  19.41x | 1841.36% |        300.05 |       0.05x |     -94.85% |
| ryml.tree           |  259.05 |  19.02x | 1801.54% |        306.34 |       0.05x |     -94.74% |
| libyaml_arena       |  101.38 |   7.44x |  644.19% |        782.75 |       0.13x |     -86.56% |
| libyaml_arena_reuse |  100.59 |   7.38x |  638.37% |        788.92 |       0.14x |     -86.46% |
| libfyaml_arena      |    0.00 |   0.00x | -100.00% |          0.00 |       0.00x |    -100.00% |
| yamlcpp_arena       |   13.62 |   1.00x |    0.00% |       5825.13 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```


## parse benchmark: dq-dense8k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-dq-dense8k-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-dq-dense8k-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: dq-dense8k

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-dq-dense8k-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-dq-dense8k-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-dense8k: MB/s](./ryml-bm-parse-dq-dense8k-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-dq-dense8k-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-dense8k: CPU time](./ryml-bm-parse-dq-dense8k-cmp-cpu_time_ms.png)](./ryml-bm-parse-dq-dense8k-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                  parse benchmark: dq-dense8k                                   |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  213.40 |   8.04x |  703.81% |          6.14 |       0.12x |     -87.56% |
| ryml.ievt_noresize  |  221.54 |   8.34x |  734.45% |          5.92 |       0.12x |     -88.02% |
| ryml.tree           |  220.21 |   8.29x |  729.45% |          5.96 |       0.12x |     -87.94% |
| libyaml_arena       |  187.91 |   7.08x |  607.80% |          6.98 |       0.14x |     -85.87% |
| libyaml_arena_reuse |  190.46 |   7.17x |  617.38% |          6.89 |       0.14x |     -86.06% |
| libfyaml_arena      |   99.90 |   3.76x |  276.30% |         13.13 |       0.27x |     -73.43% |
| yamlcpp_arena       |   26.55 |   1.00x |    0.00% |         49.39 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

